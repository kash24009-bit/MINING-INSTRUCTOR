// sheet.mjs - the HTML to PDF half of sheet.py. usage: node sheet.mjs <job.json>
// job: {root, out, footer, header, margin, docs: [{html, pdf, left, right}]}; KaTeX for every <tex>…</tex>, then Chromium.
import fs from 'fs'; import path from 'path'; import { createRequire } from 'module';
const job = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
const need = createRequire(path.join(job.node, 'x.js'));
const katex = need('katex'); try { need('katex/contrib/mhchem'); } catch (e) { }
const { chromium } = createRequire('/')('playwright');
const un = s => s.replace(/&lt;/g, '<').replace(/&gt;/g, '>').replace(/&quot;/g, '"').replace(/&#39;|&#x27;/g, "'").replace(/&amp;/g, '&');
const esc = s => s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;');
const browser = await chromium.launch(); const reports = [];
for (const d of job.docs) {
  const rep = { pdf: d.pdf, tex: 0, texErrors: [], wide: [], tall: [], images: 0, badImages: [] };
  let h = fs.readFileSync(d.html, 'utf8');
  h = h.replace(/<tex( d)?>([\s\S]*?)<\/tex>/g, (_, dd, t) => {
    rep.tex++; const src = un(t);
    try { return katex.renderToString(src, { displayMode: !!dd, throwOnError: true, strict: 'ignore', trust: false, output: 'html' }); }
    catch (e) { rep.texErrors.push([src.slice(0, 160), String(e.message).slice(0, 120)]); return '<code class="texbad">' + esc(src) + '</code>'; }
  });
  const f = d.html.replace(/\.html$/, '') + '.rendered.html'; fs.writeFileSync(f, h);
  const m = d.margin, W = Math.round((210 - m.left - m.right) * 96 / 25.4);
  const page = await browser.newPage({ viewport: { width: W, height: 1000 } });
  await page.emulateMedia({ media: 'print' }); await page.goto('file://' + f, { waitUntil: 'load' }); await page.evaluate(() => document.fonts.ready);
  await page.evaluate(() => {                                   // a short formula never breaks over two lines: up to 62 mm, and never wider than its own box
    const K = [...document.querySelectorAll('.katex')].filter(e => !e.closest('.katex-display')); for (const e of K) e.style.whiteSpace = 'nowrap';
    const free = K.map(e => { const b = e.closest('p,div,td,th,li'); if (!b) return 0; const c = getComputedStyle(b); return b.clientWidth - parseFloat(c.paddingLeft) - parseFloat(c.paddingRight); });
    const w = K.map(e => e.getBoundingClientRect().width); K.forEach((e, i) => { if (w[i] > Math.min(62 * 96 / 25.4, free[i])) e.style.whiteSpace = ''; });
  });
  await page.evaluate(() => {                                   // a long formula goes on with "= ..." on the new line, as in the board's schemes, and is never torn inside a bracket that fits on a line
    for (const h of document.querySelectorAll('.katex-html')) {
      const B = [...h.children].filter(e => e.classList.contains('base')); if (B.length < 2) continue;
      for (let i = 0; i < B.length - 1; i++) {
        const K = [...B[i].children]; let j = K.length - 1; while (j >= 0 && K[j].classList.contains('mspace')) j--;
        if (j < 1 || !K[j].classList.contains('mrel') || !K.slice(0, j).some(e => !e.matches('.strut,.mspace'))) continue;
        const st = B[i + 1].querySelector(':scope>.strut'), ref = st ? st.nextSibling : B[i + 1].firstChild; for (const e of K.slice(j)) B[i + 1].insertBefore(e, ref);
      }
      const room = (h.closest('p,div,td,th,li') || h).clientWidth; let depth = 0, g = [];
      const close = () => { if (g.length > 1 && g.reduce((w, e) => w + e.getBoundingClientRect().width, 0) < Math.min(room - 8, 110 * 96 / 25.4)) { const w = document.createElement('span'); w.style.whiteSpace = 'nowrap'; g[0].before(w); for (const e of g) w.append(e); } g = []; };
      for (const b of B) {
        g.push(b); for (const e of b.children) { const t = e.textContent; if (e.classList.contains('mopen') && /[(\[{]/.test(t)) depth++; else if (e.classList.contains('mclose') && /[)\]}]/.test(t)) depth = Math.max(0, depth - 1); }
        if (!depth) close();
      }
      close();
    }
  });
  await page.evaluate(() => {                                   // the number and the marks of a question stand level with its first line, also when a matrix makes that line tall
    const line = e => { const i = document.createElement('span'); i.style.cssText = 'display:inline-block;width:0;height:0'; e.prepend(i); const y = i.getBoundingClientRect().bottom; i.remove(); return y; };
    for (const q of document.querySelectorAll('.q')) {
      let f = [...q.children].find(e => !e.matches('.qn,.m')); if (f && f.matches('.side,div:not([class])')) f = [...f.children].find(e => e.matches('p,.pt,img')); if (!f || !f.matches('p,.pt') || f.querySelector('img')) continue;
      const y = line(f); for (const e of q.querySelectorAll(':scope>.qn,:scope>.m')) { const d = y - line(e); if (d > 2) e.style.top = d + 'px'; }
    }
  });
  const H = Math.floor((297 - m.top - m.bottom) * 96 / 25.4);
  const chk = await page.evaluate(([W, H]) => {
    const wide = [], bad = [], tall = []; let n = 0;
    for (const e of document.querySelectorAll('body *')) {
      const r = e.getBoundingClientRect(); if (!r.width || e.closest('svg') && e.tagName !== 'svg') continue;
      if (r.right > W + 1.5 && !e.closest('.katex-mathml')) wide.push([e.tagName, (e.className && e.className.baseVal === undefined ? e.className : '').toString().slice(0, 40), Math.round(r.right - W), (e.closest('[data-id]') || {}).dataset ? e.closest('[data-id]').dataset.id : '']);
    }
    // what may not be split over two pages must fit on one
    for (const e of document.querySelectorAll('img, tr, .q, .kq, .step, .keep, .sec, .topic, .front, .dir')) {
      const h = e.getBoundingClientRect().height; if (h > H && (e.tagName === 'IMG' || getComputedStyle(e).breakInside.startsWith('avoid'))) tall.push([e.tagName, (e.className || '').toString().slice(0, 40), Math.round((h - H) * 25.4 / 96)]);
    }
    for (const i of document.images) { n++; if (!i.complete || !i.naturalWidth) bad.push(i.getAttribute('src')); }
    return { wide, bad, n, tall };
  }, [W, H]);
  rep.images = chk.n; rep.badImages = chk.bad; rep.tall = chk.tall; const seen = new Set();
  rep.wide = chk.wide.filter(w => { const k = w[3] || w[0] + w[1]; if (seen.has(k)) return false; seen.add(k); return true; }).slice(0, 40);
  const st = "font-family:'Inter',sans-serif;font-size:7.4pt;color:#555;width:100%;margin:0 " + m.right + "mm 0 " + m.left + "mm;display:flex;justify-content:space-between;align-items:baseline";
  await page.pdf({
    path: d.pdf, format: 'A4', printBackground: true, displayHeaderFooter: true, tagged: false,
    margin: { top: m.top + 'mm', bottom: m.bottom + 'mm', left: m.left + 'mm', right: m.right + 'mm' },
    headerTemplate: `<div style="${st}"><span>${d.head_left || ''}</span><span>${d.head_right || ''}</span></div>`,
    footerTemplate: `<div style="${st}"><span>${d.left || ''}</span><span>${d.right || ''}</span><span>page <span class="pageNumber"></span> of <span class="totalPages"></span></span></div>`
  });
  await page.close(); reports.push(rep);
}
await browser.close(); fs.writeFileSync(job.report, JSON.stringify(reports));
