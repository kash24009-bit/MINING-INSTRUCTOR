# Chapter Test · Chemistry · Ch 7 Alcohols, Phenols and Ethers · Tue 15 Dec 2026 (ORDER of Fri 11 Dec, Block 3)
# Built by instructor/tools/build_chapter_test.py. Board questions only (INSTRUCTOR.md §2 rule 2).
# Pool, computed 11 Dec 2026 from CHE-VAULT-B02: Ch 7 questions from 2026 main, 2026 compartment and 2025 compartment
# papers, not reserved (2025 main = the mock reserve), not served, not VI, syllabus IN, with scheme lines.
SUB = 'CHE'
CHAPTER = 7
CHAPTER_NAME = 'Alcohols, Phenols and Ethers'
DATE = '2026-12-15'
DAY_LINE = 'Tue 15 Dec 2026 · end of Block 3, 8:25 to 9:30 pm'
TOTAL = 25
MINUTES = 65
MIN_PER_MARK = 2.5

SECTION_KIND = {'A': ' (multiple-choice and assertion-reason questions)',
                'D': ' (a case-based question, with an internal choice in part (b))',
                'E': ' (with an internal choice)'}
EXTRA_INSTRUCTIONS = [
    'There is no Section B in this test. Its 4 marks are carried by one more question in Section A and one more in Section C.',
    'Write every reaction as an equation, with its reagent and condition over the arrow. Draw structures where they are asked.',
    'Use of log tables and calculators is not allowed.',
]
AR_TEXT = ('**For Questions 6 and 7,** two statements are given: one labelled Assertion (A) and the other labelled '
           'Reason (R). Select the correct answer to these questions from the codes (A), (B), (C) and (D) as given below.')
BLOCKS_BEFORE = {6: [{'text': AR_TEXT, 'crop': 'AR-CODES-2026-5643'}]}

QUESTIONS = [
    # ---------------- Section A
    {'n': 1, 'sec': 'A', 'paper': '2026-5643', 'q': 2, 'why': 'must: 3° alcohol + Cu at 573 K',
     'key': {'answer': '(B) Alkenes.',
             'model': r'(B) Alkenes. A tertiary alcohol has no hydrogen on the carbon that carries –OH, so hot copper cannot dehydrogenate it; it dehydrates instead: $\ce{(CH3)3C-OH ->[Cu][573 K] (CH3)2C=CH2 + H2O}$ (2-methylpropene). With Cu at 573 K a primary alcohol gives an aldehyde and a secondary alcohol a ketone.',
             'loss': 'Option (A) Ketones, carried over from the secondary-alcohol rule.',
             'slips': 'reading "tertiary" as "secondary" (misreading what is asked).'}},
    {'n': 2, 'sec': 'A', 'paper': '2026-5612', 'q': 6, 'why': 'must: Grignard + carbonyl, the carbon count decides',
     'key': {'answer': '(C) Cyclohexylmagnesium bromide (the ring carrying –MgBr directly).',
             'model': r'(C). Count the carbons: the product, cyclohexylmethanol, has 7 C; methanal brings 1 C (it becomes the $\ce{-CH2OH}$ carbon); so the Grignard reagent must bring 6 C, the ring alone. $\ce{C6H11-MgBr + HCHO -> C6H11-CH2-OMgBr ->[H2O] C6H11-CH2OH + Mg(OH)Br}$.',
             'loss': 'Option (B), with one $\\ce{CH2}$ too many: it gives 2-cyclohexylethanol (8 C).',
             'slips': 'an atom count: count the carbons of product, carbonyl compound and reagent before choosing.'}},
    {'n': 3, 'sec': 'A', 'paper': '2025C-56S1', 'q': 12, 'why': 'must: alkyl aryl ether + HI',
     'key': {'answer': '(D) Phenol and Methyl iodide.',
             'model': r'(D). $\ce{C6H5-O-CH3 + HI -> C6H5-OH + CH3-I}$. The aryl C–O bond has partial double-bond character (resonance) and is not broken; iodide attacks the methyl carbon of the protonated ether.',
             'loss': 'Option (C) Iodobenzene and Methanol, the reverse split.',
             'slips': ''}},
    {'n': 4, 'sec': 'A', 'paper': '2026-5641', 'q': 2, 'why': 'distinguishing test (Lucas)',
     'key': {'answer': '(C) 2-methyl-2-propanol.',
             'model': r'(C). It is a tertiary alcohol, $\ce{(CH3)3C-OH}$; with Lucas reagent (conc. HCl + anhydrous $\ce{ZnCl2}$) a tertiary alcohol gives turbidity at once, a secondary one after some minutes, a primary one none at room temperature.',
             'loss': 'Option (A) 2-methyl-1-propanol: branched, but primary.',
             'slips': '-ol names: find the carbon that carries –OH ("-2-propanol") before deciding 1°, 2° or 3°.'}},
    {'n': 5, 'sec': 'A', 'paper': '2026-5621', 'q': 8, 'why': 'boiling-point order (fills the Section B marks)',
     'key': {'answer': '(C) Propan-1-ol < butan-2-ol < butan-1-ol < pentan-1-ol.',
             'model': r'(C). The boiling point rises with the number of carbon atoms (larger van der Waals forces); among isomers it falls with branching (smaller surface area), so butan-2-ol boils below butan-1-ol.',
             'loss': 'Option (A), which puts butan-2-ol above butan-1-ol.',
             'slips': 'misreading "increasing" as "decreasing".'}},
    {'n': 6, 'sec': 'A', 'paper': '2026-5643', 'q': 13, 'why': 'assertion-reason: ether + HI with a 3° group',
     'key': {'answer': '(A) Both true, and R is the correct explanation of A.',
             'model': r'(A). With a tertiary alkyl group the protonated ether breaks into the stable tertiary carbocation ($\mathrm{S_N1}$), so iodine goes to the tertiary group: $\ce{(CH3)3C-O-CH3 + HI -> (CH3)3C-I + CH3OH}$.',
             'loss': 'Option (B), from thinking the $\\mathrm{S_N1}$ route does not explain where I goes.',
             'slips': ''}},
    {'n': 7, 'sec': 'A', 'paper': '2026-5631', 'q': 14, 'why': 'assertion-reason: acidity of phenols',
     'key': {'answer': '(D) A is false, R is true.',
             'model': r'(D). Phenol is more acidic than 4-methylphenol: the electron-releasing $\ce{-CH3}$ group intensifies the negative charge on the phenoxide ion and destabilises it. So the Reason is true and the Assertion false.',
             'loss': 'Option (A), from reading "less" as "more".',
             'slips': 'misreading what is asked ("less acidic").'}},
    # ---------------- Section C
    {'n': 8, 'sec': 'C', 'paper': '2026-5611', 'q': 27, 'why': 'must: Friedel-Crafts acylation of anisole; named reactions',
     'key': {'answer': '(a) phenol to salicylaldehyde; (b) phenol to salicylic acid; (c) anisole to 2- and 4-methoxyacetophenone.',
             'model': r'''(a) Reimer–Tiemann reaction: $\ce{C6H5OH ->[(i) CHCl3 + aq NaOH][(ii) H+] C6H4(OH)CHO}$, salicylaldehyde (2-hydroxybenzaldehyde; –OH and –CHO on adjacent ring carbons; draw the ring).

(b) Kolbe's reaction: $\ce{C6H5OH ->[aq NaOH] C6H5O^{-}Na^{+} ->[(i) CO2][(ii) H+] C6H4(OH)COOH}$, salicylic acid (2-hydroxybenzoic acid; –OH and –COOH on adjacent ring carbons).

(c) Friedel–Crafts acylation of anisole: $\ce{C6H5OCH3 + CH3COCl ->[anhyd AlCl3] CH3O-C6H4-COCH3 + HCl}$, giving 2-methoxyacetophenone (minor) and 4-methoxyacetophenone (major); draw both rings.''',
             'loss': 'A reaction named but not written; the $\\ce{H+}$ (acidification) step left out of (a) or (b); one product only in (c), or $\\ce{CH3Cl}$ (alkylation) in place of $\\ce{CH3COCl}$.',
             'slips': 'an equation written in words loses the mark here; a reagent without its condition ("$\\ce{AlCl3}$" without "anhyd") is the usual half-line the teacher will cut.'}},
    {'n': 9, 'sec': 'C', 'paper': '2025C-56S1', 'q': 23, 'why': 'must: Williamson synthesis with a 3° halide; reason-why',
     'key': {'answer': '(a) methoxide is a strong base, so elimination wins; (b) intramolecular vs intermolecular H-bonding; (c) phenoxide is resonance-stabilised, alkoxide is not.',
             'model': r'''(a) Besides being a nucleophile, methoxide is a strong base. With a tertiary halide, elimination predominates over substitution, so the alkene is the main product: $\ce{(CH3)3C-Br + CH3ONa -> (CH3)2C=CH2 + CH3OH + NaBr}$ (2-methylpropene).

(b) o-Nitrophenol has intramolecular hydrogen bonding, so its molecules are not associated and it is steam volatile; p-nitrophenol has intermolecular hydrogen bonding, so its molecules are associated and it is not.

(c) The phenoxide ion is stabilised by resonance (the negative charge is delocalised over the ring); the alkoxide ion has no resonance, and the alkyl group (+I) intensifies its charge. So alcohol loses $\ce{H+}$ less readily: it is less acidic than phenol.''',
             'loss': '(a) "steric hindrance" alone, without "strong base" and "elimination"; (b) intra- and inter- swapped; (c) "phenol is more stable" in place of "phenoxide ion is more stable".',
             'slips': '-ane/-ene: the product is 2-methylprop**ene**; a reason without the word the scheme awards ("strong base", "intramolecular", "resonance") costs the mark.'}},
    {'n': 10, 'sec': 'C', 'paper': '2026C-5671', 'q': 23, 'why': 'acidity order; conversion reagent (fills the Section B marks)',
     'key': {'answer': '(a) 2,4,6-Trinitrophenol > 4-Nitrophenol > Phenol; (b) hydrogen bonding with water; (c) PCC.',
             'model': r'''(a) 2,4,6-Trinitrophenol > 4-Nitrophenol > Phenol (each –$\ce{NO2}$ withdraws electrons and stabilises the phenoxide ion).

(b) Alcohols form hydrogen bonds with water molecules; hydrocarbons cannot.

(c) Pyridinium chlorochromate (PCC), which stops at the aldehyde and leaves the C=C alone: $\ce{CH3-CH=CH-CH2OH ->[PCC] CH3-CH=CH-CHO}$ (but-2-en-1-ol to but-2-enal).''',
             'loss': '(a) the order written increasing; (c) acidified $\\ce{K2Cr2O7}$ or $\\ce{KMnO4}$ (they go on to the acid).',
             'slips': 'misreading "decreasing"; -ol/-al: the product is but-2-en**al**, an aldehyde.'}},
    # ---------------- Section D
    {'n': 11, 'sec': 'D', 'paper': '2026-5641', 'q': 29, 'why': 'a real Ch 7 case; mechanism (dehydration of ethanol)',
     'key': {'answer': '(a) three-step mechanism through the ethyl carbocation; (b)(i) no α-hydrogen, OR (b)(ii) 5-methyl-2,4-dinitrophenol; (c) –$\ce{NO2}$ withdraws and stabilises the phenoxide ion, –$\ce{OCH3}$ donates and destabilises it.',
             'model': r'''(a) Overall: $\ce{C2H5OH ->[{conc.} H2SO4][443 K] CH2=CH2 + H2O}$.

Step 1, formation of the protonated alcohol (fast): $\ce{CH3CH2-OH + H+ <=> CH3CH2-O^+H2}$.

Step 2, formation of the carbocation (slow, rate-determining): $\ce{CH3CH2-O^+H2 <=> CH3CH2^+ + H2O}$.

Step 3, loss of a proton: $\ce{H-CH2-CH2^+ <=> CH2=CH2 + H+}$.

Show the curved arrows: lone pair of O to $\ce{H+}$; C–O bond to O; C–H bond to the C–C bond.

(b)(i) A tertiary alcohol has no hydrogen on the carbon that carries –OH (no α-hydrogen), so it cannot be oxidised without breaking a C–C bond.
OR (b)(ii) 5-methyl-2,4-dinitrophenol: –OH at C-1, –$\ce{NO2}$ at C-2 and C-4 (ortho and para to –OH), –$\ce{CH3}$ at C-5; draw the ring.

(c) –$\ce{NO2}$ is electron-withdrawing: it disperses the negative charge and stabilises the o-nitrophenoxide ion. –$\ce{OCH3}$ is electron-donating: it intensifies the charge and destabilises the o-methoxyphenoxide ion. So o-nitrophenol is the stronger acid.''',
             'loss': '(a) the steps written without arrows or without the carbocation; water missing as the leaving group in step 2; (b)(ii) a nitro group put meta to –OH.',
             'slips': 'the $\\ce{H2O}$ count: step 2 must show $\\ce{H2O}$ leaving; the condition: 443 K gives ethene, 413 K gives the ether.'}},
    # ---------------- Section E
    {'n': 12, 'sec': 'E', 'paper': '2026-5621', 'q': 33, 'why': 'identification; conversions; mechanism (hydration of an alkene)',
     'key': {'answer': '(A) A ethanol, B sodium ethoxide, C iodoform, D ethoxyethane, E iodoethane. OR (B) (a) (i) aqueous $\ce{Br2}$, (ii) HBr with peroxide then hydrolysis, or $\ce{B2H6}$ then $\ce{H2O2/OH-}$, (iii) $\ce{H2}$ with Ni/Pd/Pt, or $\ce{LiAlH4}$, or $\ce{NaBH4}$; (b) three-step mechanism through a carbocation.',
             'model': r'''**(A)** A = $\ce{CH3CH2OH}$ (ethanol); B = $\ce{CH3CH2ONa}$ (sodium ethoxide); C = $\ce{CHI3}$ (iodoform); D = $\ce{CH3CH2OCH2CH3}$ (ethoxyethane); E = $\ce{CH3CH2I}$ (iodoethane).

$\ce{2CH3CH2OH + 2Na -> 2CH3CH2ONa + H2}$

$\ce{CH3CH2OH + 4I2 + 6NaOH -> CHI3 + HCOONa + 5NaI + 5H2O}$

$\ce{2CH3CH2OH ->[H2SO4][413 K] CH3CH2OCH2CH3 + H2O}$

$\ce{CH3CH2OCH2CH3 + 2HI -> 2CH3CH2I + H2O}$ (excess HI)

**OR (B)** (a) (i) Aqueous $\ce{Br2}$ (bromine water): $\ce{C6H5OH + 3Br2 -> C6H2Br3OH + 3HBr}$. (ii) HBr with peroxide, followed by hydrolysis; or $\ce{B2H6}$, then $\ce{H2O2/OH-}$: $\ce{CH3CH=CH2 ->[(i) B2H6][(ii) H2O2/OH-] CH3CH2CH2OH}$. (iii) $\ce{H2}$ with Ni/Pd/Pt; or $\ce{LiAlH4}$; or $\ce{NaBH4}$: $\ce{CH3COCH2CH3 ->[H2, Ni] CH3CH(OH)CH2CH3}$.

(b) Shown for ethene; any alkene goes the same way.

Step 1, protonation of the alkene by $\ce{H3O+}$ (electrophilic attack): $\ce{CH2=CH2 + H3O+ <=> CH3-CH2^+ + H2O}$.

Step 2, nucleophilic attack of water on the carbocation: $\ce{CH3-CH2^+ + H2O <=> CH3-CH2-O^+H2}$.

Step 3, deprotonation to form the alcohol: $\ce{CH3-CH2-O^+H2 + H2O <=> CH3-CH2-OH + H3O+}$.''',
             'loss': '(A) a compound named but its reaction not written; the iodoform reaction without NaOH; 443 K written for the ether. (B)(a)(ii) dilute acid hydration of propene gives propan-2-ol (Markovnikov), not propan-1-ol; (a)(i) $\\ce{Br2}$ in $\\ce{CS2}$ gives monobromophenols.',
             'slips': 'atom and $\\ce{H2O}$ counts in the iodoform and ether + HI equations; -ol/-one names (butan-2-one to butan-2-ol); the condition over every arrow; choose one side of the OR and answer it whole.'}},
]

KEY_FRONT = [
    '**What this test is made of.** Real CBSE board questions only: the 2026 main papers, the 2026 compartment paper 56/7/1 and the 2025 compartment paper 56/S/1, each question printed as the board printed it. The 2025 main papers are the Chemistry mock reserve and are not used; Chemistry papers before 2025 are not mined yet. Every value point below is the official marking scheme of that very paper (sets from 2025 and 2026).',
    '**What the order asked that could not be set, and why.** (1) *Section B (2 × 2, one with choice):* no 2-mark board question on Ch 7 is held outside the mock reserve, except one in a visually-impaired paper that repeats Q8(a); its 4 marks are carried by Q5 (one more MCQ) and Q10 (one more 3-mark question), so the total stays 25. (2) *An IUPAC-name item:* the only Ch 7 IUPAC items held are in the reserved 2025 main papers. (3) *A "distinguish by a test" item:* none held outside the reserve; Q4 (Lucas test) carries the test.',
    '**Not checked.** The "solved in class" lines of the Chemistry ORDER slips have not reached the instructor yet, so the test is checked against the served list only. If any question below was solved in class, tell the instructor and it is swapped for its twin.',
]
KEY_END = [
    '**Coverage of the order.** Reactions with reagent and condition: Q1, Q2, Q3, Q8, Q11(a), Q12. Reason-why: Q9, Q10(b), Q11(b)(i), Q11(c). Named reactions: Q8. Assertion-reason: Q6, Q7. Mechanism: Q11(a) (compulsory) and Q12 OR (B)(b). Order: Q5 (boiling points), Q10(a) (acidity). Distinguishing test: Q4. Conversion: Q10(c), Q12 OR (B)(a). Must-includes: Williamson with a 3° halide Q9(a); alkyl aryl ether + HI Q3; 3° alcohol + Cu at 573 K Q1; Friedel–Crafts acylation of anisole Q8(c); Grignard + carbonyl by carbon count Q2.',
]
