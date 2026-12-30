# Test · Physics · Ch 1 Electric Charges and Fields · 35 marks · 70 minutes (her order, Sun 20 Dec 2026)
# Her words: "Build chapter 1 physics test ... medium ... like 70 minutes long, so 35 marks, which should have 1 mark
# questions and 2 mark and 3 mark and 1 or 2 5 mark, as you like." A custom test (MI-03 §7), built by
# instructor/tools/build_chapter_test.py. Board questions only (INSTRUCTOR.md §2 rule 2).
# Pool, computed 20 Dec 2026 from PHY-VAULT-B13: Ch 1 questions of every regular board paper and sample paper,
# less the mock reserve (2025 and 2026 main papers), less copies, less every question the Ch 1 Pack prints as a
# model question; questions only listed in the Bank were taken first, and four questions the Pack names as a twist
# or twin example were used where the Bank-only pool had none of that kind (named in the KEY).
SUB = 'PHY'
CHAPTER = 1
CHAPTER_NAME = 'Electric Charges and Fields'
DATE = '2026-12-20'
NAME = '2026-12-20 Test Physics 35m'
TITLE = 'Test · Physics · Ch 1 Electric Charges and Fields'
KIND = 'test'
DAY_LINE = 'Built Sun 20 Dec 2026 · sit it in one sitting of 70 minutes'
TOTAL = 35
MINUTES = 70
SLIPS_LABEL = 'Slips to watch for, here (no red items of hers are on record for Ch 1).'
MIN_PER_MARK = 2.0        # her 70 minutes for 35 marks; the board's pace is about 2.5 minutes a mark (87.5 minutes)

SECTION_KIND = {'A': ' (multiple-choice questions)',
                'D': ' (with an internal choice: answer (a) or (b))'}
EXTRA_INSTRUCTIONS = [
    'There is no internal choice except in Question 20.',
    'Draw a neat labelled diagram wherever it is asked or helps your answer; write every formula before you substitute, and the unit with every answer.',
    'Use of calculators is not allowed. You may use: $\\varepsilon_0 = 8.85\\times10^{-12}\\ \\mathrm{C^2\\,N^{-1}\\,m^{-2}}$, $\\dfrac{1}{4\\pi\\varepsilon_0} = 9\\times10^{9}\\ \\mathrm{N\\,m^2\\,C^{-2}}$, $e = 1.6\\times10^{-19}$ C.',
]
BLOCKS_BEFORE = {}

BANK = 'listed in the Ch 1 Bank only (not printed in the Pack)'

QUESTIONS = [
    # ---------------- Section A (1 mark each)
    {'n': 1, 'sec': 'A', 'paper': '2023-5531', 'q': 2, 'why': 'electric field is a vector; ' + BANK,
     'key': {'answer': '(a) Electric field.',
             'model': r'(a). Electric field has a magnitude and a direction ($\vec{E} = \vec{F}/q_0$), so it is a vector. Voltage, resistivity and power have magnitude only.',
             'loss': 'Choosing (b) Voltage, because "potential" sounds like "field".',
             'slips': 'reading "not a scalar" as "a scalar": underline "not" before choosing.'}},
    {'n': 2, 'sec': 'A', 'paper': '2023-5531', 'q': 1, 'why': 'E = F/q with the sign of the electron (Pack: named as a twist example)',
     'key': {'answer': r'(b) $-(1.0\times10^{3}\ \mathrm{N/C})\,\hat{i}$.',
             'model': r'(b). $\vec{E} = \dfrac{\vec{F}}{q} = \dfrac{1.6\times10^{-16}\ \hat{i}}{-1.6\times10^{-19}} = -1.0\times10^{3}\ \hat{i}$ N/C. The electron is negative, so the field is opposite to the force on it.',
             'loss': 'Option (a): the sign of the electron’s charge dropped.',
             'slips': 'the power of ten: $10^{-16}/10^{-19} = 10^{3}$, not $10^{-3}$; the sign of $q$ for an electron.'}},
    {'n': 3, 'sec': 'A', 'paper': '2023-5543', 'q': 4, 'why': 'Coulomb force as the centripetal force; ' + BANK,
     'key': {'answer': r'(b) $\dfrac{1}{4\pi\varepsilon_0 m}\left(\dfrac{q}{v}\right)^2$.',
             'model': r'(b). The Coulomb attraction supplies the centripetal force: $\dfrac{mv^2}{r} = \dfrac{1}{4\pi\varepsilon_0}\dfrac{q^2}{r^2}$, so $r = \dfrac{1}{4\pi\varepsilon_0 m}\dfrac{q^2}{v^2}$.',
             'loss': 'Option (a): $q/v$ not squared (product of the two charges is $q^2$, and $v$ comes in as $v^2$).',
             'slips': 'rearranging for $r$: one $r$ cancels, leaving $r$ to the first power.'}},
    {'n': 4, 'sec': 'A', 'paper': '2024-5513', 'q': 2, 'why': 'superposition of forces, read from a figure; ' + BANK,
     'key': {'answer': '(B) B.',
             'model': r'(B). X (+q) is attracted towards Y (−q) and repelled away from Z (+q). The two forces are equal in size (equal distances); their components along YZ add (towards the side of Y) and the others cancel, so X starts moving parallel to ZY, towards the side of Y, and then curves towards Y as the attraction grows: path B.',
             'loss': 'Option (A): taking the start of the motion (along XA) as the whole path.',
             'slips': 'drawing the two forces before choosing: attraction points to Y, repulsion points away from Z.'}},
    {'n': 5, 'sec': 'A', 'paper': '2023-5511', 'q': 1, 'why': 'axial field of a short dipole falls as 1/r^3; ' + BANK,
     'key': {'answer': r'(b) $\vec{F}/8$.',
             'model': r'(b). On the axis of a short dipole $E = \dfrac{1}{4\pi\varepsilon_0}\dfrac{2p}{r^3}$, so $F = qE \propto \dfrac{1}{r^3}$; doubling $r$ makes the force $\dfrac{1}{2^3} = \dfrac{1}{8}$ of $\vec{F}$, in the same direction.',
             'loss': r'Option (c) $\vec{F}/4$: the point-charge $1/r^2$ law used for a dipole.',
             'slips': ''}},
    {'n': 6, 'sec': 'A', 'paper': '2023C-55C3', 'q': 1, 'why': 'torque on a dipole as a cross product; ' + BANK,
     'key': {'answer': r'(b) $P_0(E_2+E_1)\,\hat{k}$.',
             'model': r'(b). $\vec{\tau} = \vec{p}\times\vec{E} = (P_0\hat{i} - P_0\hat{j})\times(E_1\hat{i} + E_2\hat{j}) = P_0E_2(\hat{i}\times\hat{j}) - P_0E_1(\hat{j}\times\hat{i}) = P_0E_2\hat{k} + P_0E_1\hat{k} = P_0(E_1+E_2)\hat{k}$.',
             'loss': r'Option (a): $\hat{j}\times\hat{i}$ taken as $+\hat{k}$.',
             'slips': r'sign in the cross product: $\hat{j}\times\hat{i} = -\hat{k}$.'}},
    {'n': 7, 'sec': 'A', 'paper': '2023-5532', 'q': 4, 'why': 'field of an infinitely long wire (numbers); ' + BANK,
     'key': {'answer': r'(d) $1.0\times10^{-7}\ \mathrm{C\,m^{-1}}$.',
             'model': r'(d). $E = \dfrac{\lambda}{2\pi\varepsilon_0 r}$, so $\lambda = 2\pi\varepsilon_0 rE = \dfrac{rE}{2\times9\times10^{9}} = \dfrac{10^{-2}\times18\times10^{4}}{18\times10^{9}} = 1.0\times10^{-7}$ C m$^{-1}$.',
             'loss': 'Option (c): a power of ten lost (1.0 cm not converted to $10^{-2}$ m).',
             'slips': r'unit conversion cm to m, and $2\pi\varepsilon_0 = \dfrac{1}{2\times9\times10^9}$.'}},
    {'n': 8, 'sec': 'A', 'paper': '2023-5542', 'q': 6, 'why': 'force on a charge near a charged wire; ' + BANK,
     'key': {'answer': r'(b) $\dfrac{q\lambda}{2\pi\varepsilon_0 r}$.',
             'model': r'(b). $F = qE = q\cdot\dfrac{\lambda}{2\pi\varepsilon_0 r}$.',
             'loss': r'Option (c): $4\pi$ written in place of $2\pi$ (point-charge habit).',
             'slips': ''}},
    {'n': 9, 'sec': 'A', 'paper': '2024-5512', 'q': 2, 'why': 'field at the surface of a charged sphere, E = sigma/eps0; ' + BANK,
     'key': {'answer': '(A) 1.',
             'model': r'(A). At the surface $E = \dfrac{1}{4\pi\varepsilon_0}\dfrac{Q}{r^2} = \dfrac{1}{4\pi\varepsilon_0}\dfrac{\sigma\,4\pi r^2}{r^2} = \dfrac{\sigma}{\varepsilon_0}$, which does not depend on $r$. Same $\sigma$, same field: ratio 1.',
             'loss': 'Option (D) 4 or (C) 1/4: the charge kept fixed instead of the charge density.',
             'slips': r'reading what is kept the same: here it is $\sigma$, not $Q$.'}},
    {'n': 10, 'sec': 'A', 'paper': '2025C-55S3', 'q': 9, 'why': 'field outside a charged shell; ' + BANK,
     'key': {'answer': r'**No official scheme held for this paper:** key by the instructor, double-checked; the value points below are INFERRED (Q18: the first one TRANSFERRED from 55/S/1). (D) proportional to $\dfrac{1}{r^2}$ and is directed inward.',
             'model': r'(D). Gauss’s law on a concentric sphere of radius $r$: $E\cdot4\pi r^2 = \dfrac{q}{\varepsilon_0}$, so $E = \dfrac{1}{4\pi\varepsilon_0}\dfrac{q}{r^2}\propto\dfrac{1}{r^2}$; the charge is negative, so the field points towards the centre.',
             'loss': 'Option (C): the direction for a positive shell.',
             'slips': '',
             }},
    # ---------------- Section B (2 marks each)
    {'n': 11, 'sec': 'B', 'paper': '2023C-55C3', 'q': 22, 'why': 'flux of a uniform field through a plane surface, two orientations; ' + BANK,
     'key': {'answer': r'(a) 30 N C$^{-1}$ m$^2$; (b) 15 N C$^{-1}$ m$^2$.',
             'model': r'''$A = (10\ \mathrm{cm})^2 = 100\times10^{-4}\ \mathrm{m^2} = 10^{-2}\ \mathrm{m^2}$.

(a) The plane is parallel to the y-z plane, so its normal is along $\hat{i}$, along $\vec{E}$: $\phi = \vec{E}\cdot\vec{A} = EA = 3\times10^{3}\times10^{-2} = 30$ N C$^{-1}$ m$^2$.

(b) $\phi = EA\cos 60^\circ = 30\times\tfrac{1}{2} = 15$ N C$^{-1}$ m$^2$.''',
             'loss': r'Area left in cm$^2$; $\sin 60^\circ$ used in (b); unit missing.',
             'slips': r'cm$^2$ to m$^2$ is $10^{-4}$; write $\phi = EA\cos\theta$ before substituting.'}},
    {'n': 12, 'sec': 'B', 'paper': '2023C-55C1', 'q': 22, 'why': 'net flux and enclosed charge; zero flux does not mean no charge; ' + BANK,
     'key': {'answer': r'(a) $-\phi\,\varepsilon_0$; (b) No: there may be equal positive and negative charges inside (net charge zero).',
             'model': r'''(a) Net outward flux $= -2\phi + \phi = -\phi$. By Gauss’s law $\phi_{net} = \dfrac{q}{\varepsilon_0}$, so the charge enclosed $q = -\phi\,\varepsilon_0$.

(b) No. Zero net flux means only that the net charge enclosed is zero; there may be positive and negative charges inside whose sum is zero.''',
             'loss': r'(a) inward flux taken as positive (answer $+\phi\varepsilon_0$); (b) "No" with no reason loses the justification half.',
             'slips': 'the sign convention: inward flux is negative.'}},
    {'n': 13, 'sec': 'B', 'paper': '2023C-55C2', 'q': 21, 'why': 'Gauss’s law: only the enclosed charge counts; ' + BANK,
     'key': {'answer': r'$\dfrac{\phi_1}{\phi_2} = \dfrac{Q_1}{Q_1 - Q_2}$.',
             'model': r'''By Gauss’s law, flux = (charge enclosed)/$\varepsilon_0$.

$S_1$ encloses $Q_1$ only: $\phi_1 = \dfrac{Q_1}{\varepsilon_0}$. $S_2$ encloses $Q_1$ and $-Q_2$: $\phi_2 = \dfrac{Q_1 - Q_2}{\varepsilon_0}$.

$\dfrac{\phi_1}{\phi_2} = \dfrac{Q_1}{Q_1 - Q_2}$.''',
             'loss': 'Counting $-Q_2$ inside $S_1$; writing $Q_1 + Q_2$.',
             'slips': 'the sign of $-Q_2$.'}},
    {'n': 14, 'sec': 'B', 'paper': '2023-5541', 'q': 19, 'why': 'superposition of fields of point charges, from a figure; ' + BANK,
     'key': {'answer': r'$E_{net} = \dfrac{1}{4\pi\varepsilon_0}\dfrac{2\sqrt{2}\,q}{a^2}$, at $225^\circ$ to the x-axis (towards the third quadrant).',
             'model': r'''Each charge is at distance $a$ from O, so each gives $E = \dfrac{1}{4\pi\varepsilon_0}\dfrac{q}{a^2}$ at O.

Vertical dipole: $+q$ at $(0, a)$ gives a field at O along $-\hat{j}$; $-q$ at $(0, -a)$ gives a field at O towards itself, also along $-\hat{j}$. Total $\vec{E}_1 = 2E\,(-\hat{j})$.

Horizontal dipole: $+q$ at $(a, 0)$ gives a field along $-\hat{i}$; $-q$ at $(-a, 0)$ gives a field towards itself, along $-\hat{i}$. Total $\vec{E}_2 = 2E\,(-\hat{i})$.

$|\vec{E}_{net}| = \sqrt{(2E)^2 + (2E)^2} = 2\sqrt{2}\,E = \dfrac{1}{4\pi\varepsilon_0}\dfrac{2\sqrt{2}\,q}{a^2}$, directed at $225^\circ$ to the x-axis (along $-\hat{i}-\hat{j}$).''',
             'loss': 'Fields of the two charges of a dipole subtracted instead of added at O; the direction not stated.',
             'slips': 'the direction of the field of a negative charge (towards it); give the angle.'}},
    {'n': 15, 'sec': 'B', 'paper': '2023-5552', 'q': 22, 'why': 'torque on a dipole: graph and orientations (Pack: named as a twist example)',
     'key': {'answer': r'Graph of $\tau = pE\sin\theta$ (a sine curve: 0 at $0$, maximum at $\pi/2$, 0 at $\pi$, minimum at $3\pi/2$, 0 at $2\pi$); torque zero at $\theta = 0^\circ$ and $180^\circ$; maximum at $\theta = 90^\circ$ (and $270^\circ$).',
             'model': r'''$\tau = pE\sin\theta$. Graph: $\tau$ on the y-axis, $\theta$ on the x-axis; a sine curve rising from 0 at $\theta = 0$ to a maximum $pE$ at $\pi/2$, back to 0 at $\pi$, to $-pE$ at $3\pi/2$, and 0 at $2\pi$ (mark 0, $\pi$, $2\pi$ on the axis).

(i) Torque is zero when $\vec{p}$ is parallel or antiparallel to $\vec{E}$: $\theta = 0^\circ$ or $180^\circ$.

(ii) Torque is maximum when $\vec{p}$ is perpendicular to $\vec{E}$: $\theta = 90^\circ$ (or $270^\circ$).''',
             'loss': r'The graph without labelled axes or without 0, $\pi$, $2\pi$ marked; a cosine curve drawn.',
             'slips': 'label both axes and the angle values; the scheme gives the graph 1 mark.'}},
    {'n': 16, 'sec': 'B', 'paper': '2023-5543', 'q': 21, 'why': 'Gauss’s law derivation: infinitely long charged wire; ' + BANK,
     'key': {'answer': r'$E = \dfrac{\lambda}{2\pi\varepsilon_0 r}$, radially outward for $\lambda > 0$.',
             'model': r'''Diagram: the wire with a coaxial cylindrical Gaussian surface of radius $r$ and length $l$; $\vec{E}$ radially outward at a point P on the curved surface.

By symmetry $\vec{E}$ is radial and the same at every point of the curved surface; it is parallel to the flat end faces, so their flux is zero.

Flux $= E\times2\pi rl$ (curved surface only). Charge enclosed $= \lambda l$.

Gauss’s law: $E\times2\pi rl = \dfrac{\lambda l}{\varepsilon_0}$, so $E = \dfrac{\lambda}{2\pi\varepsilon_0 r}$.''',
             'loss': r'No diagram (0.5 lost); flux through the end faces not explained; charge enclosed written as $\lambda$ instead of $\lambda l$.',
             'slips': ''}},
    {'n': 17, 'sec': 'B', 'paper': '2023-5542', 'q': 24, 'why': 'Gauss’s law derivation: infinite plane sheet; ' + BANK,
     'key': {'answer': r'$E = \dfrac{\sigma}{2\varepsilon_0}$, normal to the sheet.',
             'model': r'''Diagram: the sheet with a cylindrical (or rectangular) Gaussian surface crossing it, end faces of area $A$ on either side, $\vec{E}$ normal to the sheet and away from it on both sides.

Only the two end faces have flux (the field is parallel to the side walls): $\phi = 2EA$.

Charge enclosed $q = \sigma A$. Gauss’s law: $2EA = \dfrac{\sigma A}{\varepsilon_0}$, so $E = \dfrac{\sigma}{2\varepsilon_0}$.''',
             'loss': r'Flux written as $EA$ (one face only), giving $\sigma/\varepsilon_0$; no diagram.',
             'slips': ''}},
    # ---------------- Section C (3 marks each)
    {'n': 18, 'sec': 'C', 'paper': '2025C-55S2', 'q': 22, 'why': 'Coulomb’s law in vector form, then a numerical with direction (Pack: named in a twin lineup)',
     'key': {'answer': r'**No official scheme held for this paper:** key by the instructor, double-checked; the value points below are INFERRED (Q18: the first one TRANSFERRED from 55/S/1). $\vec{F}_{21} = \dfrac{1}{4\pi\varepsilon_0}\dfrac{q_1q_2}{r_{21}^2}\,\hat{r}_{21}$; (i) 720 N; (ii) $\tan^{-1}(4/3) \approx 53^\circ$ with the x-axis.',
             'model': r'''Coulomb’s law (vector form): $\vec{F}_{21} = \dfrac{1}{4\pi\varepsilon_0}\dfrac{q_1q_2}{r_{21}^2}\,\hat{r}_{21}$, the force on $q_2$ due to $q_1$, $\hat{r}_{21}$ the unit vector from $q_1$ to $q_2$.

(i) $r = \sqrt{3^2 + 4^2}$ cm $= 5$ cm $= 0.05$ m. $F = \dfrac{9\times10^{9}\times10\times10^{-6}\times20\times10^{-6}}{(0.05)^2} = \dfrac{1.8}{2.5\times10^{-3}} = 720$ N.

(ii) Like charges repel, so the force on $q_2$ is along the line from $q_1$ to $q_2$, away from $q_1$: along $3\hat{i} + 4\hat{j}$. Angle with the x-axis: $\tan\theta = \dfrac{4}{3}$, $\theta = \tan^{-1}\dfrac{4}{3} \approx 53.1^\circ$.''',
             'loss': 'The vector form without the unit vector (or its meaning); $r$ left in cm; the direction not justified.',
             'slips': r'powers of ten: $10\times10^{-6}\times20\times10^{-6} = 2\times10^{-10}$; $(0.05)^2 = 2.5\times10^{-3}$.'}},
    {'n': 19, 'sec': 'C', 'paper': '2024-5511', 'q': 22, 'why': 'flux of a non-uniform field through a cube, then charge by Gauss’s law; ' + BANK,
     'key': {'answer': r'(a) $0.5$ N m$^2$ C$^{-1}$; (b) $q = 0.5\,\varepsilon_0 \approx 4.4\times10^{-12}$ C.',
             'model': r'''The field is along $\hat{i}$, so only the two faces normal to the x-axis have flux. From the figure the left face is at $x = 0.1$ m and the right face at $x = 0.2$ m; each face has area $(0.1)^2 = 10^{-2}$ m$^2$.

(a) Left face (area vector along $-\hat{i}$): $\phi_L = -E_LA = -(500\times0.1)(0.1)^2 = -0.5$ N m$^2$ C$^{-1}$.

Right face (area vector along $+\hat{i}$): $\phi_R = E_RA = (500\times0.2)(0.1)^2 = 1$ N m$^2$ C$^{-1}$.

Net flux $\phi = \phi_L + \phi_R = 0.5$ N m$^2$ C$^{-1}$.

(b) Gauss’s law: $\phi = \dfrac{q}{\varepsilon_0}$, so $q = \phi\,\varepsilon_0 = 0.5\times8.85\times10^{-12} \approx 4.4\times10^{-12}$ C.''',
             'loss': 'Left face taken at $x = 0$ (the cube starts at $x = 0.1$ m); the sign of the left-face flux; unit missing.',
             'slips': 'reading the figure: the cube begins 0.1 m from O.'}},
    # ---------------- Section D (5 marks)
    {'n': 20, 'sec': 'D', 'paper': '2023-5511', 'q': 31, 'why': 'Coulomb’s law and Gauss’s law / equatorial field of a dipole (Pack: parts named as twist and twin examples; no Bank-only 5-mark question exists)',
     'key': {'answer': r'(a) (i) statement and $\vec{F}_{12} = \dfrac{1}{4\pi\varepsilon_0}\dfrac{q_1q_2}{r_{12}^2}\hat{r}_{12}$; (ii) the $1/r^2$ of Coulomb’s law cancels the $r^2$ of the area, so flux is independent of $r$; (iii) $\vec{F} = \dfrac{q^2}{4\sqrt{2}\pi\varepsilon_0a^2}(\hat{i}+\hat{j})$. OR (b) (i) $\vec{E} = -\dfrac{\vec{p}}{4\pi\varepsilon_0(r^2+a^2)^{3/2}}$; (ii) 8 times; (iii) $E = \dfrac{2\sqrt{2}\,q}{4\pi\varepsilon_0}$ (with $q$ in C, field in N/C), along DC.',
             'model': r'''**(a)** (i) Coulomb’s law: the force between two point charges is directly proportional to the product of their magnitudes and inversely proportional to the square of the distance between them; it acts along the line joining them. $\vec{F}_{12} = \dfrac{1}{4\pi\varepsilon_0}\dfrac{q_1q_2}{r_{12}^2}\hat{r}_{12}$.

(ii) Gauss’s law comes from computing the flux of a point charge’s field through a sphere: $E = \dfrac{1}{4\pi\varepsilon_0}\dfrac{q}{r^2}$ (a $1/r^2$ factor) times the area $4\pi r^2$ (an $r^2$ factor). The two cancel, so the flux $q/\varepsilon_0$ does not depend on $r$. This happens only because the field falls exactly as $1/r^2$.

(iii) Diagram: A ($q$) at the origin, B ($2q$) at $(a, a)$. $\vec{r}_{AB} = a\hat{i} + a\hat{j}$, $r = \sqrt{2}\,a$.

$\vec{F} = \dfrac{1}{4\pi\varepsilon_0}\dfrac{q\cdot2q}{(\sqrt{2}a)^2}\cdot\dfrac{a\hat{i} + a\hat{j}}{\sqrt{2}a} = \dfrac{1}{4\pi\varepsilon_0}\dfrac{q^2}{\sqrt{2}a^2}(\hat{i}+\hat{j}) = \dfrac{q^2}{4\sqrt{2}\pi\varepsilon_0a^2}(\hat{i}+\hat{j})$.

**OR (b)** (i) Diagram: $-q$ and $+q$ separated by $2a$, $\vec{p}$ from $-q$ to $+q$; P at distance $r$ on the perpendicular bisector; $\vec{E}_{+q}$, $\vec{E}_{-q}$ and the resultant at P, angle $\theta$.

$E_{+q} = E_{-q} = \dfrac{1}{4\pi\varepsilon_0}\dfrac{q}{r^2+a^2}$. Their components normal to the axis cancel; the components along the axis add, opposite to $\vec{p}$:

$\vec{E} = -(E_{+q}+E_{-q})\cos\theta\,\hat{p} = -\dfrac{2qa}{4\pi\varepsilon_0(r^2+a^2)^{3/2}}\hat{p} = -\dfrac{\vec{p}}{4\pi\varepsilon_0(r^2+a^2)^{3/2}}$, with $\cos\theta = \dfrac{a}{\sqrt{r^2+a^2}}$.

(ii) For a far point ($r\gg a$), $\vec{E} = -\dfrac{\vec{p}}{4\pi\varepsilon_0r^3}$. With $r\to r/2$, $\vec{E}\to-\dfrac{8\vec{p}}{4\pi\varepsilon_0r^3}$: the field becomes 8 times.

(iii) The diagonals of a square of side $\sqrt{2}$ m are 2 m, so each dipole has length 2 m ($a = 1$ m) and $p_1 = p_2 = 2q$ C m, along OA and OD (from $-q$ to $+q$). They are at right angles: $p_{net} = \sqrt{p_1^2+p_2^2} = 2\sqrt{2}\,q$, along the bisector, towards AD.

O lies on the equatorial line of the net dipole at $r = 0$, $a = 1$ m: $E = \dfrac{1}{4\pi\varepsilon_0}\dfrac{p_{net}}{(0+1^2)^{3/2}} = \dfrac{2\sqrt{2}\,q}{4\pi\varepsilon_0} = 2\sqrt{2}\,kq$, opposite to $\vec{p}_{net}$: along DC (towards BC).''',
             'loss': '(a)(i) statement without "along the line joining them"; (a)(iii) the unit vector left out; (b)(i) the field not written in vector form (0.5 deducted, as the scheme says); (b)(iii) direction missing.',
             'slips': '(b)(ii): $(r/2)^3 = r^3/8$, so 8 times, not 4; choose one side of the OR and answer it whole.'}},
]

KEY_FRONT = [
    '**What this test is made of.** Real CBSE board questions on Ch 1 only, each printed as the board printed it (cropped from the board’s own paper, nothing retyped): 2023 main papers, 2023 compartment papers, 2024 main papers and the 2025 compartment papers. The 2025 and 2026 main papers are the Physics mock reserve and are not used.',
    '**Seen before?** Every unreserved Ch 1 board question is already in the Ch 1 Pack or its Bank. None of these 20 is a Pack model question. 16 are only listed in the Bank. Four are named in the Pack as a short twist or twin example: Q2, Q15, Q18 and Q20. If your Professor worked any of them with you in class, tell the instructor and it will be swapped for its twin.',
    '**Level.** Medium, as she asked: standard board forms of every Ch 1 idea (Coulomb’s law, superposition, field, field of a wire, sheet and shell, dipole, torque, flux, Gauss’s law), no case study, no assertion-reason (none held outside the reserve and the Pack’s model questions).',
    '**Time.** 70 minutes for 35 marks, her order: 2 minutes a mark. The board’s pace is about 2½ minutes a mark (87½ minutes for 35), so this test is about 17 minutes tighter than the board.',
    '**Scheme lines.** From the official marking scheme of each paper, word for word. Q10 and Q18 come from 2025 compartment papers whose scheme is not in the records: their value points are the miner’s INFERRED lines (Q18’s first line is TRANSFERRED from the sister paper 55/S/1), and each answer was solved twice by independent routes: key by the instructor, double-checked. Mark them by the same value points.',
]
KEY_END = [
    '**Coverage.** Coulomb’s law and superposition: Q3, Q4, Q18, Q20(a). Electric field: Q1, Q2, Q14. Dipole: Q5, Q6, Q15, Q20(b). Field of a wire, sheet, sphere and shell: Q7, Q8, Q9, Q10, Q16, Q17. Flux and Gauss’s law: Q11, Q12, Q13, Q19, Q20(a)(ii).',
]
