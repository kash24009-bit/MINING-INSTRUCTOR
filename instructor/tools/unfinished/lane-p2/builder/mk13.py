import csv, io
I = {
 'one':   "Probability of one event: favourable outcomes over all outcomes",
 'add':   "P(A ∪ B), exactly one, neither: the addition rule and Venn diagrams",
 'count': "Conditional probability by counting: P(E|F) = n(E ∩ F)/n(F)",
 'defn':  "The definition P(E|F) = P(E ∩ F)/P(F), with given probabilities",
 'union': "P(A ∪ B) together with a conditional probability: first find P(A ∩ B)",
 'rel':   "What a relation between P(A|B) and P(B|A) tells about A and B",
 'read':  "Read P(E|F) or its complement off the data of a case",
 'comp':  "Properties of conditional probability: P(E′|F) = 1 − P(E|F), P(E′|F′)",
 'mult':  "Multiplication theorem P(E ∩ F) = P(E)·P(F|E): draws without replacement",
 'check': "Check whether two events are independent, or mutually exclusive",
 'prop':  "Properties of independent events: their complements are independent too",
 'least': "All, none or at least one of several independent events: multiply",
 'exact': "Exactly one, exactly two, at most one: add the separate cases",
 'unk':   "Find an unknown probability of independent events",
 'turns': "Two players take turns until one wins: an infinite geometric series",
 'part':  "Name the events E₁, E₂, … of a case and write their probabilities",
 'total': "Theorem of total probability: P(A) = P(E₁)P(A|E₁) + P(E₂)P(A|E₂) + …",
 'move':  "Total probability when balls are moved from one bag to another first",
 'bayes': "Bayes' theorem: the probability of a cause, P(E₁|A)",
 'doubt': "Bayes' theorem with a guess, a lie or a lost card",
 'del':   "Random variable, its probability distribution and mean (not in the 2026-27 syllabus)",
}
R = [
 ('*', 'uid:2023-6533-Q05', 'unk'),
 ('*', 'uid:2026-6531-Q37-i', 'part'),
 ('*', 'code:MA-13-006|MA-13-03[1-9]|MA-13-04[456]', 'del'),
 ('*', 'code:MA-13-015|MA-13-016|MA-13-024|MA-13-047', 'add'),
 ('*', 'code:MA-13-001|MA-13-008', 'count'),
 ('*', 'code:MA-13-011|MA-13-025|MA-13-048', 'defn'),
 ('*', 'code:MA-13-022', 'union'),
 ('*', 'code:MA-13-023|MA-13-041', 'rel'),
 ('*', 'code:MA-13-013', 'read'),
 ('*', 'code:MA-13-012|MA-13-021|MA-13-042', 'comp'),
 ('*', 'code:MA-13-002|MA-13-017', 'mult'),
 ('*', 'code:MA-13-003|MA-13-020', 'check'),
 ('*', 'code:MA-13-010|MA-13-019|MA-13-027|MA-13-043|MA-13-051', 'unk'),
 ('*', 'code:MA-13-028|MA-13-030', 'prop'),
 ('*', 'code:MA-13-018 exactly|only one|at ?most|one red and one', 'exact'),
 ('*', 'code:MA-13-009|MA-13-018|MA-13-026', 'least'),
 ('*', 'code:MA-13-029|MA-13-050', 'exact'),
 ('*', 'code:MA-13-049', 'turns'),
 ('*', r'code:MA-13-004 transfer|\bput into\b', 'move'),
 ('*', 'code:MA-13-004', 'total'),
 ('*', r'code:MA-13-005 guess|truth|\blies?\b|\blost\b', 'doubt'),
 ('*', 'code:MA-13-005', 'bayes'),
 ('T-13-01', r'P\([^)]*[/|]|given that|known that', 'defn'),
 ('T-13-01', '.', 'one'),
 ('T-13-02', '.', 'mult'),
 ('T-13-03', '.', 'check'),
 ('T-13-04', 'probability that|E_1', 'part'),
 ('T-13-04', '.', 'total'),
 ('T-13-05', '.', 'bayes'),
 ('T-13-06', '.', 'del'),
]
with open('instructor/packs/MAT-CH13-rules.csv', 'w', encoding='utf-8', newline='') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(['topic_id', 'keywords', 'idea'])
    for t, k, i in R: w.writerow([t, k, I[i]])
S = [
 ('T-13-01', '13.2', 'Conditional Probability'), ('T-13-02', '13.3', 'Multiplication Theorem on Probability'), ('T-13-03', '13.4', 'Independent Events'),
 ('T-13-04', '13.5.2', "Theorem of Total Probability, then Bayes' Theorem"), ('T-13-05', '13.5.2', "Theorem of Total Probability, then Bayes' Theorem"),
 ('T-13-06', '13.6', 'Random Variables and its Probability Distributions (left out of the rationalised printing)'),
]
INTRO = ('13.1', 'Introduction (the probability rules of Class 11)')
sec = {'one': INTRO, 'add': INTRO, **{k: S[0][1:] for k in ('count', 'defn', 'union', 'rel', 'read')}, 'comp': ('13.2.1', 'Properties of Conditional Probability'),
       'mult': S[1][1:], **{k: S[2][1:] for k in ('check', 'prop', 'least', 'exact', 'unk', 'turns')}, 'part': ('13.5.1', 'Partition of a Sample Space'),
       'total': S[3][1:], 'move': S[3][1:], 'bayes': S[4][1:], 'doubt': S[4][1:], 'del': S[5][1:]}
order = ['one', 'add', 'count', 'defn', 'union', 'rel', 'read', 'comp', 'mult', 'check', 'prop', 'least', 'exact', 'unk', 'turns', 'part', 'total', 'move', 'bayes', 'doubt', 'del']
p = 'instructor/packs/ncert_sections.csv'
old = open(p, encoding='utf-8', newline='').read()
rows = [r for r in csv.reader(io.StringIO(old)) if r and not (r[0] == 'MAT' and r[1] == '13')]
rows += [['MAT', '13', t, a, b] for t, a, b in S] + [['MAT', '13', 'idea:' + I[k], *sec[k]] for k in order]
with open(p, 'w', encoding='utf-8', newline='') as f:
    csv.writer(f, lineterminator='\n').writerows(rows)
print(len(R), 'rules,', len(I), 'ideas; longest name', max(len(x) for x in I.values()))
