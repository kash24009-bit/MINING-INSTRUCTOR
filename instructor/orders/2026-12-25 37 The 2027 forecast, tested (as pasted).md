# The 2027 forecast, tested on her own vaults, 25 December 2026

Made on Friday 25 December 2026, 10:03 to about 10:20 in the morning, while she was in class. She asked: is the prediction prompt really the finest you can write? It wasn't: it told Claude Code to test a list, but not which way of predicting wins. So the ways were tested first. The prompt that came out of it is **file 37a** (she got it as "2027 prediction prompt.md"). It holds the winning program with control numbers.

## Her word

- The priority list, the marks and the papers are to rest on what is likely to come in 2027. A PDF bank of the most likely questions for each subject. Mock papers built on the prediction, her name on them. Charts with proof. Every subject, PE and English too.
- Account one ("Kashvi") is the main source of everything, and its Claude Code is connected to her repositories.

## The contest

Data: `instructor/index/physics.csv`, `chemistry.csv`, `maths.csv` on the newest branch of her Instructor's repository (6,978, 6,478 and 4,460 rows) and the PE and English vaults. Every paper was rebuilt question by question and adds up to 70 or 80. Nine tests: Physics, Chemistry, Maths; the main papers of 2024, 2025 and 2026, each told only from the years before. Measured: the share of a paper's marks held by someone who has learnt the first N of the list, the better side of a choice counted.

| Way of predicting | Kinds of question, mean of the first 50 to 300 | Topics, mean of the first 10 to 40 |
| --- | --- | --- |
| at random | 28.5 | 38.8 |
| last year only | 44.5 | 60.8 |
| recent years count more | 47.7 to 48.4 | 61.0 |
| "due" ones doubled | 48.3 | 60.7 |
| pulled towards the topic (three strengths) | 48.4 to 48.8 | not run |
| all years the same | 48.6 | 60.7 |
| the same, compartment and VI papers 0.35 | **49.2** | 61.0 |
| the same, and the sample paper 0.1 | **49.3** | **61.3** |
| chosen greedily on whole old papers (two kinds) | 47.2 | 61.1 |
| a perfect list, seen afterwards | 69.0 | 67.4 |

Machine learning (ridge, boosted trees, random forest, their mean, half and half) could only be tested on 2025 and 2026: 49.8 to 50.8 against 50.6 for the plain count (kinds), 60.8 to 61.9 against 61.0 (topics). Less than one mark in a hundred, not the same winner each time.

## What it says

1. **Chapters are almost certain.** Told from 2023 to 2025, the chapter marks of 2026 were missed by 0.04 marks on average in Chemistry, 0.46 in Maths, 0.66 in Physics.
2. **Topics are strong.** HIGH is the list down to 60% of the expected marks, MEDIUM down to 85%.

| Told for 2026 | HIGH topics | held of the real marks | random | perfect list | HIGH and MEDIUM | held |
| --- | --- | --- | --- | --- | --- | --- |
| Physics | 33 of 108 | 59% | 36% | 71% | 61 | 87% |
| Chemistry | 21 of 73 | 63% | 32% | 68% | 40 | 91% |
| Maths | 17 of 54 | 60% | 38% | 64% | 33 | 87% |
| PE | 17 of 51 | 59% | 39% | | 32 | 81% |

3. **Single kinds of question are weak.** The 25 surest kinds each stood on one given paper 16 times in 100 (Physics), 28 (Chemistry), 36 (Maths). On at least one of the year's 15 to 18 papers: 68, 80 and 88. So no question is ever sold to her as "will come".
4. **"Due" is a myth.** Asked in 2 of the 3 years before: came back in 48% of cases when it had come last year, in 47% when it had paused. What counts is in how many years it came: 1 of 3 gives 21 to 23%, 2 of 3 gives 47 to 48%, 3 of 3 gives 70%. (INSTRUCTOR.md 6.2 has "gap analysis"; the prompt replaces it.)
5. **Almost word for word:** 11% (Physics), 27% (Chemistry), 17% (Maths) of the marks of 2026 had an older question that reads nearly the same (letter groups, numbers blanked out, similarity 0.8). A wording asked in three or more earlier years came back in 2026 in 52 to 54% of cases, on one given paper in 8, 13 and 21%.
6. **New kinds:** 9% (Physics), 13% (Chemistry) and 6% (Maths) of the marks of 2026 were of kinds never asked before.
7. **The chance told is honest:** told 10, 30, 49, 70, 91% · came 14, 36, 49, 66, 81%. The program corrects for it.
8. **English chapters can't be told.** Link between 2024-25 and 2026, chapter by question: Q7 0.00, Q8 -0.71, Q9 -0.27, Q10 0.03, Q11 -0.59, Q12 0.16, Q13 0.68. The form of the 13 questions is fixed.
9. PE has one main paper a year, no pattern codes yet, and some questions without a topic. Its list is the thinnest.

## The lists for 2027 (chapter: topic (expected marks on one paper))

**Physics**

*HIGH:* 11: Einstein's photoelectric equation; particle nature of light (2.8) · 14: Intrinsic and extrinsic semiconductors (p-type, n-type) (2.1) · 9: Total internal reflection; optical fibres (1.7) · 10: Young's double-slit experiment; fringe width (1.7) · 4: Force on a moving charge in uniform magnetic and electric fields (1.7) · 14: Semiconductor diode: I-V characteristics in forward and reverse bias (1.6) · 8: Electromagnetic spectrum (radio, micro, IR, visible, UV, X, gamma) and … (1.5) · 10: Diffraction due to a single slit; width of central maximum (1.5) · 3: Drift velocity, mobility and their relation with current (1.4) · 11: Matter waves; de Broglie relation (1.3) · 14: Energy bands in conductors, semiconductors and insulators (1.3) · 9: Lens maker's formula (1.3) · 9: Refraction of light through a prism (1.3) · 10: Interference; coherent sources and sustained interference (1.3) · 14: Application of junction diode: diode as a rectifier (1.2) · 8: Electromagnetic waves and their characteristics (1.2) · 9: Astronomical telescopes (refracting and reflecting) and their magnifying … (1.2) · 9: Microscopes and their magnifying powers (1.2) · 12: Alpha-particle scattering experiment (1.1) · 12: Bohr model; radius of the nth orbit (1.1) · 7: Reactance and impedance (1.1) · 10: Reflection and refraction of a plane wave using wavefronts; proof of the … (1.1) · 14: p-n junction (0.9) · 12: Hydrogen line spectra (0.9) · 4: Biot-Savart law; field on the axis of a circular current loop (0.9) · 7: Transformer (0.9) · 11: Experimental study of the photoelectric effect (0.9) · 6: Self-induction (0.9) · 13: Composition and size of the nucleus (0.9) · 12: Velocity and energy of the electron in the nth orbit (0.9) · 13: Binding energy per nucleon and its variation with mass number (0.8) · 2: Parallel-plate capacitor with and without dielectric (0.8) · 9: Lenses; thin lens formula; magnification (0.8) · 4: Conversion of a galvanometer into an ammeter and a voltmeter (0.8) · 3: Internal resistance; potential difference and emf of a cell (0.8)

*MEDIUM:* 13: Mass-energy relation; mass defect (0.7) · 9: Reflection of light; spherical mirrors; mirror formula (0.7) · 2: Potential energy of a system of two point charges (0.7) · 9: Power of a lens; combination of thin lenses in contact (0.7) · 5: Para-, dia- and ferromagnetic substances with examples (0.7) · 3: Electrical energy and power (0.7) · 7: AC generator (0.7) · 3: Electrical resistivity and conductivity (0.7) · 6: Electromagnetic induction; Faraday's laws (0.7) · 9: Refraction of light (0.7) · 7: Resonance (0.6) · 4: Force between two parallel current-carrying conductors; definition of … (0.6) · 3: Kirchhoff's rules (0.6) · 6: Induced emf and current (0.6) · 6: Lenz's law (0.6) · 7: LCR series circuit (0.6) · 3: Combination of cells in series and in parallel (0.6) · 6: Mutual induction (0.6) · 4: Torque on a current loop in a uniform magnetic field (0.6) · 2: Combination of capacitors in series and in parallel (0.6) · 3: Wheatstone bridge (0.6) · 8: Displacement current (0.5) · 9: Refraction at spherical surfaces (0.5) · 10: Wavefront and Huygens' principle (0.5) · 3: Temperature dependence of resistance (0.5) · 4: Current loop as a magnetic dipole; magnetic dipole moment (0.5) · 4: Moving coil galvanometer; current sensitivity (0.5) · 2: Electric potential; potential difference (0.5)

**Chemistry**

*HIGH:* 8: Chemical Reactions (aldehydes and ketones) (5.0) · 9: Chemical Reactions (amines) (2.9) · 4: General properties of the Transition Elements (d-Block) (2.7) · 3: factors influencing rate of reaction: rate law and rate constant; order … (2.5) · 7: Alcohols and Phenols: acidity and chemical reactions of phenols (2.3) · 6: Chemical Reactions: reactions of haloalkanes: nucleophilic substitution … (2.3) · 1: Abnormal Molecular Masses (1.9) · 3: integrated rate equations (1.9) · 2: Conductance of Electrolytic solutions: variation of conductivity with … (1.9) · 10: Carbohydrates: classification; monosaccharides glucose and fructose (1.8) · 3: Temperature Dependence of the rate of a reaction (1.7) · 9: Preparation of Amines (1.7) · 10: Carbohydrates: D-L configuration; oligosaccharides and polysaccharides … (1.6) · 5: Bonding in coordination compounds: crystal field theory; colour and … (1.6) · 8: Physical Properties and Chemical Reactions (carboxylic acids) (1.6) · 4: Some Important Compounds of Transition Elements (1.6) · 2: Nernst Equation (1.6) · 1: Colligative Properties (1.5) · 1: Ideal and Non-Ideal Solutions (1.5) · 5: Bonding in coordination compounds: valence bond theory; shapes and … (1.5) · 7: Ethers (1.3)

*MEDIUM:* 2: Electrolytic Cells and Electrolysis (1.2) · 6: Chemical Reactions: reactions of haloarenes: nucleophilic and … (1.1) · 10: Proteins: amino acids, peptide bond, polypeptides (1.1) · 7: Alcohols and Phenols: chemical reactions of alcohols; identification of … (1.0) · 5: Definition of Some important terms pertaining to Coordination Compounds (1.0) · 8: Preparation of Aldehydes and Ketones (1.0) · 10: Nucleic Acids (1.0) · 5: Isomerism in Coordination Compounds (1.0) · 4: Transition elements: colour, magnetic properties, catalysis, interstitial compounds, alloys (1.0) · 9: Diazonium salts: preparation, reactions, use in synthesis (1.0) · 5: Nomenclature of Coordination Compounds (1.0) · 2: Conductance of Electrolytic solutions (1.0) · 1: Determination of Molar Mass (1.0) · 2: Nernst Equation: relation between Gibbs energy change and EMF of a cell … (0.9) · 2: Batteries (0.9) · 6: Chemical Reactions: optical activity and stereochemistry of substitution (0.9) · 7: Alcohols and Phenols: preparation of alcohols and phenols (0.8) · 4: The Lanthanoids (0.8)

**Maths**

*HIGH:* 8: Applications in finding the area under simple curves, especially lines … (5.3) · 12: Graphical method of solution for problems in two variables, feasible and … (5.0) · 11: Cartesian equation and vector equation of a line (3.7) · 4: Consistency, inconsistency and number of solutions of system of linear … (3.2) · 7: Basic properties of definite integrals and evaluation of definite … (3.1) · 6: Maxima and minima (3.0) · 1: Types of relations: reflexive, symmetric, transitive and equivalence … (2.7) · 2: Definition, range, domain, principal value branch (2.6) · 1: One to one and onto functions (2.6) · 6: Rate of change of quantities (2.3) · 11: Skew lines, shortest distance between two lines (2.2) · 10: Vector (cross) product (2.2) · 10: Scalar (dot) product (2.0) · 6: Increasing/decreasing functions (2.0) · 3: Operations on matrices: Addition and multiplication and multiplication … (1.9) · 13: Independent events (1.8) · 13: Bayes' theorem (1.8) · 9: Solutions of linear differential equation of the type: dy/dx + py = q … (1.7)

*MEDIUM:* 9: Solutions of homogeneous differential equations of first order and first … (1.6) · 6: Simple problems, named so in the syllabus: real-life questions on derivatives (1.5) · 13: Conditional probability (1.5) · 7: Integration of a variety of functions by partial fractions (1.5) · 4: Adjoint and inverse of a square matrix (1.4) · 5: Second order derivatives (1.3) · 13: Total probability (1.3) · 10: Position vector of a point, negative of a vector, components of a vector … (1.3) · 11: Angle between two lines (1.3) · 7: Integration of a variety of functions by parts (1.3) · 7: Integration of a variety of functions by substitution (1.2) · 7: Evaluation of simple integrals of the following types and problems based … (1.1) · 3: Transpose of a matrix, symmetric and skew symmetric matrices (1.1) · 9: Solution of differential equations by method of separation of variables (1.1) · 4: Determinant of a square matrix (1.1)

**PE**

*HIGH:* 1: Fixtures and their procedures: knock-out (bye and seeding) and league … (4.2) · 4: Organisations promoting disability sports (Special Olympics, Paralympics) … (4.1) · 10: Types of and methods to develop strength, endurance and speed (4.0) · 2: Common postural deformities (knock knee, bow legs, flat foot, round) … (3.2) · 7: Sports injuries: classification (soft tissue; bone and joint), causes … (2.6) · 5: Macro and micro nutrients: food sources and functions (2.6) · 8: Projectile in sports (2.2) · 6: Rikli and Jones senior citizen fitness test (chair stand, arm curl, chair) … (2.1) · 6: Fitness test: SAI Khelo India fitness test in school (age 5-8 / classes) … (2.1) · 8: Friction and sports (2.0) · 3: Hypertension: procedure, benefits and contraindications of its asanas and … (1.8) · 9: Psychological attributes in sports: self-esteem, mental imagery … (1.7) · 4: Strategies to make physical activities accessible for children with … (1.7) · 1: other questions of this unit (1.7) · 8: Equilibrium (dynamic and static) and centre of gravity, and their … (1.6) · 1: Various committees and their responsibilities (pre, during and post event) (1.5) · 9: other questions of this unit (1.3) · 3: other questions of this unit (1.3) · 9: Personality: definition and types (Jung's classification and the Big Five) … (1.3)

*MEDIUM:* 5: Eating for weight control: a healthy weight, the pitfalls of dieting … (1.3) · 9: Meaning, concept and types of aggression in sports (1.3) · 7: Physiological factors determining the components of physical fitness (1.3) · 7: Effect of exercise on the cardio-respiratory system (1.2) · 8: Newton's laws of motion and their application in sports (1.2) · 10: Types of and methods to develop flexibility and coordinative ability (1.1) · 2: Female athlete triad (osteoporosis, amenorrhoea, eating disorders) (1.1) · 4: Advantages of physical activities for children with special needs (1.0) · 7: other questions of this unit (1.0) · 7: Effect of exercise on the muscular system (1.0) · 6: Measurement of cardio-vascular fitness: Harvard step test or Rockport … (0.9) · 1: Functions of sports events management (planning, organising, staffing) … (0.9) · 3: Obesity: procedure, benefits and contraindications of its asanas and … (0.9) · 4: other questions of this unit (0.9) · 10: Introduction to the sports training cycle: micro, meso and macro cycle (0.9) · 10: Concept of talent identification and talent development in sports (0.8)

The LOW topics are not in this file. They held 9 to 19% of the marks of 2026. **The list says where to start, never what to leave out** (her Instructor's rule 9).

## To go on

- The finished PDFs (priority list with three charts, the most likely questions, the prediction papers) are built by file 37a in Claude Code, repository `mining-instructor`. Look for them on its newest branch under `instructor/predictions/2027/` and `papers/`.
- **Secret:** she sits the prediction papers and the mocks herself. Never tell her what is in them.
- When the Physics paper has been written (16 February), score the list the same day.
- The other long job of that morning (Packs and Banks for every chapter, mocks Maths and Chemistry 1 to 10, English and PE) is in file 37b.
