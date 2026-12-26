"""Twist examples, twin lineup, case passages, practice sets, lock list, pattern lines."""
import sys; sys.path.insert(0,'/tmp/claude-0/s/886891288772/scratchpad/check')
from chk import *; import packnums as N, points as P
from milib import TYPE_WORDS
by=collections.defaultdict(list)
for r in v.I: by[label(r)].append(r)
def ws(t): return re.sub(r'\s+',' ',t or '').strip()
W={'MCQ':'MCQ','AR':'assertion-reason','NUM':'numerical','APP':'application','PRF':'proof','CON':'explain or give reason'}
LAB=P.LAB
for ch in CHS:
    F=N.famdata(ch); c=collections.Counter()
    for I in P.ideas(ch):
        pt=None
        for n,l in I['L']:
            m=re.match(r'^(\d+)\. \*\*',l)
            if m: pt=int(m.group(1))
            if pt==4 and l.startswith('    - '):
                m=re.match(r'^    - (.+?) \((\d+)\): (.*)$',l)
                if not m: c['twist line not read']+=1; say('  ?',ch,n,l[:200]); continue
                ty,_,rest=m.groups(); labs=LAB.findall(rest)
                if not labs: c['twist without example: '+re.sub(r'\d+','#',rest)[:40]]+=1; continue
                r=by[labs[0]][0]; c['twist examples']+=1
                if W.get(r['q_type'])!=ty: c['TYPE DIFFERS']+=1; say('  type',ch,n,ty,'vault',r['q_type'],labs[0])
                q=re.match(re.escape(labs[0])+r' \[([\d.]+)\]: (.*)$',rest)
                if q:
                    t=q.group(2).replace(' *(figure in the paper: ask the instructor)*',''); cut=t.endswith('...'); t=t[:-3].rstrip() if cut else t
                    full=ws(r['stem'])+((' — '+ws(r['options'])) if r['options'] else '')
                    c['twist quote '+('prefix ok' if full.startswith(t) else 'DIFFERS')]+=1
                    if not full.startswith(t): say('  quote',ch,n,t,'|| vault:',full[:200])
                    if abs(float(q.group(1))-v.marks(r))>1e-9: c['MARKS DIFFER']+=1; say('  marks',ch,n,q.group(1),v.marks(r))
                    if r['has_figure']=='y' and 'figure in the paper' not in rest: c['figure not said']+=1; say('  figure not said',ch,n,labs[0])
                # simplest / newest: only that an open example exists
            if pt==11 and 'Twin lineup' in l:
                for piece in l.split('**Twin lineup:** ')[1].split(' | '):
                    if piece.strip()=='the model question': c['lineup: model']+=1; continue
                    m=LAB.match(piece)
                    if not m: c['lineup piece without label']+=1; say('  lineup',ch,n,piece[:200]); continue
                    r=by[m.group(0)][0]; t=piece[m.end():].lstrip(': ').strip(); cut=t.endswith('...'); t=t[:-3].rstrip() if cut else t
                    src=[ws(r['givens']),ws(r['stem'])]
                    if any(s.startswith(t) for s in src): c['lineup ok']+=1
                    else: c['LINEUP DIFFERS']+=1; say('  lineup',ch,n,m.group(0),'|',t,'|| givens:',src[0][:220])
            if pt==10 and 'Case passages' in l:
                for lab in LAB.findall(l):
                    r=by[lab][0]; c['case labels']+=1
                    if not r['case_id']: c['NOT A CASE']+=1; say('  not a case part',ch,n,lab)
                # completeness: every open regular case part of the idea named?
                want={label(x['o']) if kind(x['o']) in N.REG else label(x['reg'][0]) for x in F.values() if x['idea']==I['name'] and x['reg'] and not x['sec'] and not x['dele'] and any(q['case_id'] for q in x['reg'])}
                got=set(LAB.findall(l))
                if want-got: c['case parts not named']+=len(want-got)
    print('==',ch,dict(c))
    # practice sets, lock list and patterns
    sec=None; idea_sec={i['idea']:i['section_no'] for i in rd(f'instructor/packs/MAT-CH{ch}-ideas.csv')}
    pc=collections.Counter()
    for n,l in enumerate(lines(PACK[ch]),1):
        if l.startswith('## '): sec=l
        m=re.match(r'^- \*\*§([\d.]+)\*\* (.*)$',l)
        if m:
            for part in m.group(2).rstrip('.').split('; '):
                ty,_,lab=part.partition(': ')
                for la in LAB.findall(lab):
                    r=by[la][0]; f=F[v.family(r)]; pc['practice labels']+=1
                    if r['instance_id'] in SEC: pc['SECRET']+=1
                    if idea_sec.get(f['idea'])!=m.group(1): pc['WRONG SECTION']+=1; say('  practice section',ch,n,la,idea_sec.get(f['idea']))
                    if W.get(r['q_type'])!=ty.strip(): pc['TYPE']+=1; say('  practice type',ch,n,la,ty,r['q_type'])
                    if r['has_figure']=='y': pc['figure question set as practice']+=1; say('  practice question with a figure',ch,n,la)
        if sec and sec.startswith('## The lock list') and l.startswith('- '):
            m=re.match(r'^- (.+) · (.+?) · (\d+)×$',l); 
            if not m: say('  lock?',ch,n,l); continue
            f=[x for x in F.values() if x['idea']==m.group(1) and x['reg'] and not x['sec'] and not x['dele'] and W[x['o']['q_type']]==m.group(2)]
            pc['lock '+('ok' if len(f)==int(m.group(3)) else 'DIFFERS')]+=1
            if len(f)!=int(m.group(3)): say('  lock',ch,n,l,'vault open',len(f))
        if sec and (sec.startswith('## MCQ and') or sec.startswith('## Deriv')) and l.startswith('- '): say('  ',ch,n,l)
    print('   ',dict(pc))
