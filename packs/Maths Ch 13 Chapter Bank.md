# Maths · Chapter 13 Probability · Chapter Bank

*Every usable board question of the chapter, grouped by idea, with its scheme lines word for word (2026-12-28; based on 5 mined years, 2022, 2023, 2024, 2025, 2026). Reserved questions are listed by uid only, at the end; single questions held back for her own papers are left out. Text in *[note: …]* inside a scheme line is the miner's reading note (what the scheme drew, how its marks were printed), not the board's words.*


## 1. Probability of one event: favourable outcomes over all outcomes (§13.1)

- **Board 2023 · 65/B · Q38(i) (VI paper) [2]: (i) What is the probability that the number on the drawn card is greater than 4 ? *[note: given above this part in the paper: ten cards numbered 1 to 10 mixed in a box; one card drawn at random, as in the passage]***
    - S = {1, 2, 3, ..., 9, 10}; (i) P(getting number > 4) = P(5 or 6 or 7 or 8 or 9 or 10) *[note: the first two equations of this line are printed with no mark of their own]* **[1]**
    - = 6/10 or 3/5 **[1]**
- **Compartment 2023 · 65/C/1 · Q36(i) [1]: (i) Find the probability that the age of the selected student is a composite number. *[note: given above this part in the paper: ages of 10 students: 16, 17, 15, 14, 19, 17, 16, 19, 16, 15 years; one student selected at random, each equally likely (photograph)]* *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (i) P(age of selected student is a composite number) = P(age is 14, 15 or 16) = 6/10 = 3/5 **[1]**

## 2. P(A ∪ B), exactly one, neither: the addition rule and Venn diagrams (§13.1)

- **Board 2026 · 65/1/1 · Q31B [3]: The probability of simultaneous occurrence of atleast (sic) one of the two events X and Y is a. If the probability that exactly one of the events X, Y occurs is b, prove that P(X') + P(Y') = 2 - 2a + b.** (also in 2 other sets)
    - P(X U Y) = a **[0.5]**
    - P(X U Y) - P(X n Y) = b; hence, P(X n Y) = a - b **[1]**
    - P(X') + P(Y') = [1 - P(X)] + [1 - P(Y)] **[1]**
    - = 2 - [P(X) + P(Y)] = 2 - [P(X U Y) + P(X n Y)] = 2 - [a + (a - b)] = 2 - 2a + b **[0.5]**

## 3. Conditional probability by counting: P(E|F) = n(E ∩ F)/n(F) (§13.2)

- **SQP 2026-27 · Q17 [1]: A die is thrown twice. What is the probability that at least one number is 4, given the sum of the numbers appearing is a multiple of 5? — A) 3/5 | B) 4/5 | C) 3/7 | D) 4/7**
    - (D) **[1]**
- **Board 2026 · 65/2/1 · Q31B [3]: Mother, Father and Son line up at random for a family picture. Let events E : Son on one end and F : Father in the middle. Find P(E/F).** (also in 2 other sets)
    - There are 3 people - Mother (M), Father (F), Son (S). Sample Space = {MFS, MSF, FMS, FSM, SMF, SFM}; Total possible arrangements = 6 **[1]**
    - Given E : Son on one end, F : Father in the middle; P(E n F) = P(Son on one end and Father in the middle) = 2/6, P(F) = 2/6 **[1]**
    - Therefore P(E|F) = P(E n F)/P(F) = 1 **[1]**
- **Board 2026 · 65/5/1 · Q31A(i) [1.5]: (a) A die is rolled. Consider events : A = {1, 2, 5}, B = {3, 5}, C = {2, 3, 4, 5} and hence find : (i) P(A|C) and P(C|A)** (also in 2 other sets)
    - (a) (i) P(A|C) = n(A n C)/n(C) = 2/4 or 1/2 **[1]**
    - and P(C|A) = n(C n A)/n(A) = 2/3 **[0.5]**
- **Board 2026 · 65/5/1 · Q31A(ii) [1.5]: (a) A die is rolled. Consider events : A = {1, 2, 5}, B = {3, 5}, C = {2, 3, 4, 5} and hence find : (ii) P(A n B|C) and P(A U B|C)** (also in 2 other sets)
    - (ii) P(A n B|C) = n(A n B n C)/n(C) = 1/4 **[1]**
    - and P(A U B|C) = n[(A U B) n C]/n(C) = 3/4 **[0.5]**
- **Board 2026 · 65/B · Q18 (VI paper) [1]: In a family with three children, the probability that the eldest child is a boy, given that the family has at least one boy, is : — A) 1/2 | B) 1/3 | C) 2/3 | D) 4/7**
    - (D) **[1]**
- **Board 2023 · 65/2/1 · Q12 [1]: If the sum of numbers obtained on throwing a pair of dice is 9, then the probability that number obtained on one of the dice is 4, is : — A) 1/9 | B) 4/9 | C) 1/18 | D) 1/2**
    - (D) **[1]**
- **Board 2023 · 65/B · Q38(ii) (VI paper) [2]: (ii) If it is known that the number on the drawn card is greater than 4, then what is the probability that it is an even number ? *[note: given above this part in the paper: number on the card greater than 4; ten cards numbered 1 to 10 mixed in a box; one card drawn at random, as in the passage]***
    - (ii) A: getting even number = {2, 4, 6, 8, 10} **[0.5]**
    - B: getting number greater than 4 = {5, 6, 7, 8, 9, 10} **[0.5]**
    - A intersection B = {6, 8, 10}; Now P(A|B) = P(A intersection B)/P(B) = (3/10)/(6/10) = 1/2 *[note: the first two equations of this line are printed with no mark of their own]* **[1]**
- **Compartment 2023 · 65/C/1 · Q36B(iii) [2]: (iii) (b) A student was selected at random and his age was found to be greater than 15 years. Find the probability that his age is a prime number. *[note: given above this part in the paper: ages of 10 students: 16, 17, 15, 14, 19, 17, 16, 19, 16, 15 years; one student selected at random, each equally likely (photograph); the selected student's age is greater than 15 years]* *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (iii) (b) A : getting Prime number = {17, 19}; B : age is greater than 15 years = {16, 17, 19}; A n B = {17, 19} **[1]**
    - P(A|B) = P(A n B)/P(B) = 2/3 *[note: sic; counting the 10 equally likely students, P(B) = 7/10 (ages 16, 16, 16, 17, 17, 19, 19) and P(A n B) = 4/10, so P(A|B) = 4/7; 2/3 takes the three ages 16, 17, 19 as equally likely]* **[1]**
- **Board 2022 (Term 2) · 65/2/1 · Q4 [2]: A pair of dice is thrown. It is given that the sum of numbers appearing on both dice is an even number. Find the probability that the number appearing on at least one die is 3.** (also in 2 other sets)
    - A: number appearing on at least one die is 3; B: sum of numbers appearing on both dice is even; Clearly, A n B = {(3,1), (3,5), (1,3), (5,3), (3,3)} **[0.5]**
    - P(A/B) = P(A n B)/P(B) = (5/36)/(18/36) **[1]**
    - = 5/18 **[0.5]**
- **Board 2022 (Term 2) · 65/3/1 · Q6A [2]: A pair of dice is thrown and the sum of the numbers appearing on the dice is observed to be 7. Find the probability that the number 5 has appeared on atleast (sic) one die.** (also in 2 other sets)
    - A: sum is 7; B: 5 has appeared at least on one die (one bracket for the two lines) **[0.5]**
    - A n B = {(2,5), (5,2)} **[0.5]**
    - P(B/A) = P(A n B)/P(A) = (2/36)/(6/36) = 1/3 **[1]**
- **Board 2022 (Term 2) · 65/4/3 · Q3 [2]: Three friends A, B and C got their photograph clicked. Find the probability that B is standing at the central position, given that A is standing at the left corner.**
    - E_1: B is standing at centre position; E_2: A is standing at left corner (one bracket for the two lines) **[0.5]**
    - P(E_1|E_2) = P(E_1 n E_2)/P(E_2) = (1/6)/(2/6) = 1/2 *[note: one 1½, printed beside the numbers; the formula line above them carries no mark of its own]* **[1.5]**
- **Board 2022 (Term 2) · 65/B/5 · Q5 [2]: In a toss of three different coins, find the probability of coming up of three heads, if it is known that at least one head comes up.**
    - Let E_1: getting three heads, E_2: getting at least one head; P(E_2) = 7/8; P(E_1 n E_2) = 1/8 *[note: printed ½ + ½ in one cell; this row P(E_2) = 7/8]* **[0.5]**
    - Let E_1: getting three heads, E_2: getting at least one head; P(E_2) = 7/8; P(E_1 n E_2) = 1/8 *[note: printed ½ + ½ in one cell; this row P(E_1 n E_2) = 1/8]* **[0.5]**
    - P(E_1 | E_2) = P(E_1 n E_2)/P(E_2) = (1/8)/(7/8) **[0.5]**
    - = 1/7 **[0.5]**

## 4. The definition P(E|F) = P(E ∩ F)/P(F), with given probabilities (§13.2)

- **Board 2026 · 65/1/1 · Q19 [1]: Assertion (A): In an experiment of throwing an unbiased die, the probability of getting a prime number given that number appearing on the die being odd is 2/3. Reason (R): For any two events A and B, P(A|B) = P(A U B)/P(B)** (also in 2 other sets)
    - (C) **[1]**
- **Board 2023 · 65/3/1 · Q14 [1]: If P(A n B) = 1/8 and P(A-bar) = 3/4, then P(B/A) is equal to : — A) 1/2 | B) 1/3 | C) 1/6 | D) 2/3**
    - (a) **[1]**
- **Board 2023 · 65/5/1 · Q17 [1]: If for any two events A and B, P(A) = 4/5 and P(A n B) = 7/10, then P(B/A) is equal to — A) 1/10 | B) 1/8 | C) 7/8 | D) 17/20** (also in 2 other sets)
    - (c) **[1]**
- **Board 2023 · 65/5/1 · Q19 [1]: Assertion (A): Two coins are tossed simultaneously. The probability of getting two heads, if it is known that at least one head comes up, is 1/3. Reason (R): Let E and F be two events with a random experiment, then P(F/E) = P(E n F)/P(E).** (also in 2 other sets)
    - (a) **[1]**
- **Board 2022 (Term 2) · 65/1/1 · Q4 [2]: Let A and B be two events such that P(A) = 5/8, P(B) = 1/2 and P(A/B) = 3/4. Find the value of P(B/A).** (also in 2 other sets)
    - P(A/B) = P(A n B)/P(B) = 3/4 => P(A n B) = 3/8 **[1]**
    - P(B/A) = P(B n A)/P(A) = (3/8)/(5/8) = 3/5 **[1]**
- **Board 2022 (Term 2) · 65/4/1 · Q1 [2]: A bag contains 3 red and 4 white balls. Three balls are drawn at random, one-by-one without replacement from the bag. If the first ball drawn is red in colour, then find the probability that the remaining two balls drawn are also red in colour.**
    - A: First ball drawn is red; B: Remaining two balls are red (one bracket for the two lines) **[0.5]**
    - P(B/A) = P(B n A)/P(A) = (1/35)/(3/7) = 1/15 *[note: printed 1+½ in one cell; this row the substituted fraction (1/35)/(3/7); the formula above it carries no mark of its own]* **[1]**
    - P(B/A) = P(B n A)/P(A) = (1/35)/(3/7) = 1/15 *[note: printed 1+½ in one cell; this row the value 1/15]* **[0.5]**
- **Compartment 2022 · 65/6/1 · Q14(b) [2]: (b) If a face showing an even number has turned up, then what is the probability that it is the face with 2 or 4 ? *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (b) A: face shows 2 or 4; B: even face have *[note: sic; has]* turned up; Required probability = P(A/B) = P(A n B)/P(B); here P(A n B) = P(2) + P(4) = 0.24 + 0.18 = 0.42 *[note: the 1 is printed beside this last value; the lines above it carry no mark of their own]* **[1]**
    - P(B) = P(2) + P(4) + P(6) = 0.56 **[0.5]**
    - therefore P(A/B) = 0.42/0.56 = 3/4 **[0.5]**

## 5. P(A ∪ B) together with a conditional probability: first find P(A ∩ B) (§13.2)

- **Board 2026 · 65/5/1 · Q18 [1]: If 3P(A) = P(B) = 3/5 and P(A|B) = 2/3, then P(A U B) is : — A) 3/5 | B) 1/5 | C) 2/15 | D) 2/5** *[instructor's note: the printed data contradict each other: P(A) = 1/5, but P(A ∩ B) = P(A|B)·P(B) = 2/5, more than P(A); the key is what the addition rule gives all the same]* (also in 2 other sets)
    - (D) **[1]**
- **Compartment 2026 · 65/7/2 · Q18 [1]: For events A and B, if P(B) = 3/5, P(A/B) = 1/2 and P(A U B) = 4/5, then P(A) is : — A) 1/2 | B) 3/5 | C) 1/5 | D) 3/10**
    - (A) **[1]**
- **Compartment 2026 · 65/7/3 · Q18 [1]: If P(A) = 0.3, P(B) = 0.7 and P(B/A) = 0.5, then P(A U B) is : — A) 0.35 | B) 0.85 | C) 0.5 | D) 0.21**
    - (B) **[1]**
- **Compartment 2026 · 65/B/7 · Q18 (VI paper) [1]: If P(A) = 0.5, P(B) = 0.7 and P(B/A) = 0.6, then P(A U B) is equal to : — A) 0.78 | B) 0.9 | C) 0.48 | D) 0.96**
    - (B) **[1]**
- **Compartment 2025 · 65/B/S · Q18 (VI paper) [1]: If P(A) = 0.3, P(B) = 0.4 and P(A U B) = 0.6, then P(A|B) + P(B|A) equals : — A) 5/12 | B) 1/4 | C) 1/3 | D) 7/12**
    - (D) **[1]**
- **Board 2023 · 65/4/2 · Q16 [1]: For two events A and B, if P(A) = 0.4, P(B) = 0.8 and P(B/A) = 0.6, then P(A U B) is : — A) 0.24 | B) 0.3 | C) 0.48 | D) 0.96**
    - (d) **[1]**

## 6. What a relation between P(A|B) and P(B|A) tells about A and B (§13.2)

- **Board 2026 · 65/B · Q16 (VI paper) [1]: If events A and B are such that P(A|B) = P(B|A), then : — A) A subset B but A != B | B) A = B | C) A n B = phi | D) P(A) = P(B)**
    - (D) **[1]**
- **Board 2023 · 65/2/2 · Q8 [1]: If A and B are two events such that P(A/B) = 2 * P(B/A) and P(A) + P(B) = 2/3, then P(B) is equal to — A) 2/9 | B) 7/9 | C) 4/9 | D) 5/9**
    - (A) **[1]**

## 7. Read P(E|F) or its complement off the data of a case (§13.2)

- **Board 2026 · 65/3/1 · Q37(ii) [1]: (ii) A student is selected at random from a group of dropout students. What is the probability that the student will not qualify the examination ? *[note: given above this part in the paper: 40% of students appearing were dropouts, the rest regular students of class XII; 5% of dropouts qualify; 10% of regular students qualify]* *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (ii) Probability that the selected student from the group of dropout will not qualify the examination = 95/100 or 19/20 **[1]**
- **Board 2026 · 65/5/1 · Q37(i) [1]: Find the probability that : (i) The person taking vaccine A_2 will get infected. *[note: given above this part in the paper: vaccines A_1, A_2, A_3 given to 25%, 35%, 40% of the population; probabilities of protection 60%, 55%, 50% respectively]*** (also in 2 other sets)
    - (i) P (Person taking vaccine A_2 will be infected) = 45% or 0.45 **[1]**
- **Board 2024 · 65/5/1 · Q38(ii) [1]: (ii) Let A denotes (sic) the event of customer paying second month's bill in time, then find P(A|E_1) and P(A|E_2). *[note: given above this part in the paper: 70% of customers pay the first month bill in time; P(pay in time next month | paid in time) = 0.8; P(pay in time next month | not paid in time) = 0.4; A the event of paying the second month's bill in time]*** (also in 2 other sets)
    - (ii) P(A|E_1) = 0.8, P(A|E_2) = 0.4 **[1]**

## 8. Properties of conditional probability: P(E′|F) = 1 − P(E|F), P(E′|F′) (§13.2.1)

- **Compartment 2026 · 65/7/1 · Q25B [2]: (b) If P(A) = 3/8, P(B) = 1/2 and P(A n B) = 1/4, find P(bar(A)/bar(B)).** (also in 2 other sets)
    - (b) As, P(A U B) = (3 + 4 - 2)/8 = 5/8 **[1]**
    - So, P(bar(A)|bar(B)) = P(bar(A) n bar(B))/P(bar(B)) = (1 - P(A U B))/(1 - P(B)) **[0.5]**
    - Thus, P(bar(A)|bar(B)) = (3/8)/(1/2) = 3/4 **[0.5]**
- **Board 2023 · 65/3/2 · Q10 [1]: For any two events A and B, if P(A-bar) = 1/2, P(B-bar) = 2/3 and P(A n B) = 1/4, then P(A-bar/B-bar) equals : — A) 3/8 | B) 8/9 | C) 1/8 | D) 1/4**
    - One mark should be awarded to everyone who has attempted this question. *[note: no key letter printed]* **[1]**

## 9. Multiplication theorem P(E ∩ F) = P(E)·P(F|E): draws without replacement (§13.3)

- **Compartment 2026 · 65/7/1 · Q25A [2]: (a) A box contains cards numbered 1 to 22. Two cards are drawn simultaneously without replacement and their numbers are noted. What is the probability that both numbers are even ?** (also in 2 other sets)
    - (a) As, box contain 11 even numbers and 11 odd numbers. **[0.5]**
    - P (Both even numbers) = (11/22) x (10/21) or 11C2/22C2 **[1]**
    - Thus, P (Both even numbers) = 5/21 **[0.5]**
- **Compartment 2025 · 65/B/S · Q31A(i) (VI paper) [1.5]: (a) Two balls are drawn at random without replacement from a box containing 3 black and 7 red balls. Find the probability that : (i) both balls are red.**
    - (i) P(both balls are red) = (7/10) x (6/9) = 7/15 *[note: printed 1+ ½ in one cell; this row the 1, (7/10) x (6/9)]* **[1]**
    - (i) P(both balls are red) = (7/10) x (6/9) = 7/15 *[note: printed 1+ ½ in one cell; this row the ½, = 7/15]* **[0.5]**
- **Compartment 2025 · 65/B/S · Q31A(ii) (VI paper) [1.5]: (a) Two balls are drawn at random without replacement from a box containing 3 black and 7 red balls. Find the probability that : (ii) first ball is black and the second is red.**
    - (ii) P(first ball is black and second is red) = (3/10) x (7/9) = 7/30 *[note: printed 1+ ½ in one cell; this row the 1, (3/10) x (7/9)]* **[1]**
    - (ii) P(first ball is black and second is red) = (3/10) x (7/9) = 7/30 *[note: printed 1+ ½ in one cell; this row the ½, = 7/30]* **[0.5]**
- **Compartment 2022 · 65/6/1 · Q3 [2]: A bag contains cards numbered 1 to 25. Two cards are drawn at random, one after the other, without replacement. Find the probability that the number on each card is a multiple of 7.** (also in 2 other sets)
    - Multiples of 7 from 1 to 2 *[note: sic; 1 to 25, the numbers on the cards]* are 7, 14, 21 **[0.5]**
    - P (number on each card is a multiple of 7) = 3/25 x 2/24 = 1/100 **[1.5]**
- **Compartment 2022 · 65/B/6 · Q3 (VI paper) [2]: Two cards are drawn at random without replacement from a well-shuffled deck of 52 playing cards. Find the probability of getting both cards of the same colour.**
    - Of the 52 cards 26 are red and 26 are black; same colour means both red or both black **[0.5]**
    - P (both cards of the same colour) = 26/52 x 25/51 + 26/52 x 25/51 = 25/51 **[1.5]**

## 10. Check whether two events are independent, or mutually exclusive (§13.4)

- **Board 2026 · 65/5/1 · Q31B [3]: (b) A box contains 6 cards numbered 1 to 6. A student is asked to pick up two cards, one by one after replacement and note down the numbers on the cards. Let A be the event of getting sum of the numbers on two cards as 10, and B, the event of a number other than 4 on the first card selected. Find P(A and B) and find whether the events A and B are independent events or not.** (also in 2 other sets)
    - (b) A = {(4, 6), (6, 4), (5, 5)} or n(A) = 3 **[0.5]**
    - n(B) = 30, n(A n B) = 2 **[0.5]**
    - P(A n B) = 2/36 **[0.5]**
    - P(A) = 3/36 = 1/12, P(B) = 30/36 = 5/6 **[0.5]**
    - P(A).P(B) = 5/72 != P(A n B) **[0.5]**
    - Hence A and B are not independent **[0.5]**
- **Compartment 2026 · 65/B/7 · Q35B (VI paper) [5]: (b) Three coins are tossed simultaneously. Consider the event A to be getting 'three heads or three tails', B 'at most two heads' and C 'at least two heads'. Of the pairs (A, C) and (B, C), find which are independent and which are dependent.**
    - (b) Here Sample Space = {HHH, HHT, HTH, THH, HTT, THT, TTH, TTT} **[0.5]**
    - Given events are A: Three heads or three tails, B: At most two heads, C: At least two heads. Here P(A) = 2/8 = 1/4, P(B) = 7/8, P(C) = 4/8 = 1/2 **[1.5]**
    - Also P(A n C) = 1/8 and P(B n C) = 3/8 **[1]**
    - Here P(A).P(C) = (1/4) x (1/2) = 1/8 = P(A n C). So, A and C are independent events. **[1]**
    - P(B).P(C) = (7/8) x (1/2) = 7/16 != 3/8 = P(B n C). So, B and C are not independent events. **[1]**
- **Board 2024 · 65/B · Q31A (VI paper) [3]: (a) A card is randomly drawn from a well-shuffled pack of 52 playing cards. Events A and B are defined as under : A : Getting a card of diamond; B : Getting a queen. Determine whether the events A and B are independent or not.**
    - P(A) = P(diamond) = 13/52 = 1/4 **[0.5]**
    - P(B) = P(queen) = 4/52 = 1/13 **[0.5]**
    - P(A n B) = P(queen of diamond) = 1/52 **[0.5]**
    - Since P(A). P(B) = 1/52 = P(A n B) **[1]**
    - => A and B are independent events. **[0.5]**
- **Board 2023 · 65/2/3 · Q31B [3]: (b) A fair coin and an unbiased die are tossed. Let A be the event, "Head appears on the coin" and B be the event, "3 comes on the die". Find whether A and B are independent events or not.**
    - Or: (b) S = Sample space = {H1, H2, H3, H4, H5, H6, T1, T2, T3, T4, T5, T6} **[1]**
    - therefore P(A) = 6/12 = 1/2, P(B) = 2/12 = 1/6, P(A n B) = 1/12 **[1.5]**
    - => P(A n B) = P(A) . P(B) = 1/12, therefore A & B are independent events. **[0.5]**
- **Compartment 2023 · 65/B/C · Q31A(i) (VI paper) [2]: (a) Let A and B be the events such that P(A) = 1/2, P(B) = 7/12 and P(not A or not B) = 1/4. Find whether A and B are (i) mutually exclusive**
    - (a) P(A' union B') = 1/4 => P(A intersection B)' = 1/4 **[1]**
    - => 1 - P(A intersection B) = 1/4 => P(A intersection B) = 3/4 != 0, therefore A and B are not mutually exclusive. *[note: sic; the data are impossible: P(A intersection B) = 3/4 > P(A) = 1/2; the scheme marks it as printed, with no note; Q-151]* **[1]**
- **Compartment 2023 · 65/B/C · Q31A(ii) (VI paper) [1]: (a) Let A and B be the events such that P(A) = 1/2, P(B) = 7/12 and P(not A or not B) = 1/4. Find whether A and B are (ii) independent.** *[instructor's note: the data are impossible: P(A ∩ B) = 3/4 is more than P(A) = 1/2; the scheme marks the question as printed]*
    - P(A) . P(B) = (1/2) . (7/12) = 7/24 != P(A intersection B), therefore A and B are not independent. **[1]**
- **Board 2022 (Term 2) · 65/5/1 · Q6A [2]: (a) Events A and B are such that P(A) = 1/2, P(B) = 7/12 and P(bar(A) U bar(B)) = 1/4 (sic). Find whether the events A and B are independent or not.** (also in 2 other sets)
    - P(A) = 1/2, P(B) = 7/12, P(bar(A) U bar(B)) = 1/4; P(bar(A) U bar(B)) = P(bar(A n B)) = 1 - P(A n B) **[0.5]**
    - P(A n B) = 1 - 1/4 = 3/4 *[note: sic; 3/4 exceeds P(A) = 1/2, which is impossible: the paper's data are inconsistent and the scheme marks them as printed, with no remark]* **[0.5]**
    - P(A) x P(B) = 1/2 x 7/12 = 7/24 **[0.5]**
    - P(A) x P(B) != P(A n B); therefore A and B are not independent *[note: the ½ is printed beside the conclusion]* **[0.5]**

## 11. Properties of independent events: their complements are independent too (§13.4)

- **Compartment 2026 · 65/7/1 · Q17 [1]: If two events A and B are independent, then which of the following statements is not correct ? — A) bar(A) and B are independent. | B) Being independent does not indicate that they are mutually exclusive. | C) P(bar(A) n bar(B)) = [1 - P(bar(A))] [1 - P(bar(B))]. | D) P(bar(A) n bar(B)) = [1 - P(A)] [1 - P(B)].** (also in 2 other sets)
    - (C) **[1]**
- **Board 2026 · 65/B · Q20 (VI paper) [1]: Assertion (A): For two independent events A and B, P(A|B) = P(A). Reason (R): A and B are independent events, then P(A n B) = P(A) . P(B).**
    - (A) **[1]**
- **Board 2023 · 65/5/2 · Q18 [1]: If A and B are two independent events such that P(A) = 1/3 and P(B) = 1/4, then P(B'/A) is — A) 1/4 | B) 1/8 | C) 3/4 | D) 1**
    - (c) **[1]**
- **Board 2023 · 65/B · Q18 (VI paper) [1]: Two events A and B will be independent, if : — A) A and B are mutually exclusive | B) P(A) = P(B) | C) P(A'B') = [1 - P(A)] [1 - P(B)] | D) P(A) + P(B) = 1**
    - (c) **[1]**
- **Compartment 2023 · 65/B/C · Q20 (VI paper) [1]: Assertion (A): Given two independent events A and B such that P(A) = 0.3 and P(B) = 0.6, then P(A and not B) = 0.12. Reason (R): For two independent events A and B, P(A and B) = P(A) . P(B).**
    - (a) **[1]**

## 12. All, none or at least one of several independent events: multiply (§13.4)

- **SQP 2026-27 · Q16 [1]: The probability that it rains on a particular day is 1/5. Assuming weather conditions of any two days are independent, find the probability that it rains on three consecutive days. — A) 4/5 | B) 1/5 | C) 1/25 | D) 1/125**
    - (D) **[1]**
- **Board 2026 · 65/2/1 · Q31A(i) [2]: (a) The probability of hitting the target by a trained sniper is three times the probability of not hitting the target on a stormy day due to high wind speed. [figure] The sniper fired two shots on the target on a stormy day when wind speed was very high. Find the probability that (i) target is hit *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (i) Let probability of not hitting = p; Therefore Probability of hitting = 3p; p + 3p = 1 => p = 1/4; So, Probability of hitting, P(H) = 3/4, Probability of not hitting, P(bar(H)) = 1/4 **[1]**
    - Now, P(Target is hit) = 1 - P(bar(H) bar(H)) = 1 - (1/4) * (1/4) = 15/16 **[1]**
- **Board 2026 · 65/2/1 · Q31A(ii) [1]: (a) The probability of hitting the target by a trained sniper is three times the probability of not hitting the target on a stormy day due to high wind speed. [figure] The sniper fired two shots on the target on a stormy day when wind speed was very high. Find the probability that (ii) atleast (sic) one shot misses the target. *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (ii) P(at least one shot misses the target) = 1 - P(HH) = 1 - (3/4) * (3/4) = 7/16 **[1]**
- **Board 2026 · 65/4/1 · Q18 [1]: A box contains 4 red, 5 blue and 1 green marble. A child randomly takes out a marble from the box, notes down the colour and puts it back in the box. If the activity is repeated 3 times, what is the probability that at least one marble is red ? — A) 27/125 | B) 8/125 | C) 2/125 | D) 98/125**
    - (D) **[1]**
- **Board 2026 · 65/4/2 · Q18 [1]: The probability that it will rain tomorrow in cities A, B and C is 60%, 70% and 80% respectively. The probability that it will rain tomorrow in at least one of the cities is : — A) 3/250 | B) 244/250 | C) 1 | D) 9/10**
    - (B) **[1]**
- **Board 2026 · 65/4/3 · Q18 [1]: The probability that a particular item is available in three shops A, B and C is 4/5, 3/4 and 2/3 respectively. If a person visits all the three shops to buy the item, then what is the probability that it will be available in at least one of the shops ? — A) 59/60 | B) 1 | C) 1/60 | D) 9/60**
    - (A) **[1]**
- **Board 2026 · 65/B · Q17 (VI paper) [1]: The probability of getting an odd prime number on each die, when a pair of dice is rolled, is : — A) 1/18 | B) 1/9 | C) 1/36 | D) 1/6**
    - (B) **[1]**
- **Board 2026 · 65/B · Q38(i) (VI paper) [1]: (i) One ball is drawn at random from each of the two bags. Find the probability of getting both red balls. *[note: given above this part in the paper: Bag I: 5 red and 6 black balls; Bag II: 3 red and 4 black balls; one ball drawn at random from each bag]***
    - (i) P(RR) = (5/11) . (3/7) = 15/77 **[1]**
- **Compartment 2026 · 65/B/7 · Q16 (VI paper) [1]: A coin is tossed 3 times. The probability of getting at least one head is : — A) 1/8 | B) 3/8 | C) 7/8 | D) 1/2**
    - (C) **[1]**
- **Compartment 2026 · 65/B/7 · Q17 (VI paper) [1]: A die is thrown once and a card is selected at random from a pack of 52 playing cards. The probability of getting a number greater than 4 and a card of Hearts is : — A) 1/3 | B) 1/4 | C) 7/12 | D) 1/12**
    - (D) **[1]**
- **Board 2025 · 65/B · Q18 (VI paper) [1]: A and B appeared for an interview for two vacancies. The probability of A's selection is 1/5 and that of B's selection is 1/3. The probability that none of them is selected is : — A) 11/15 | B) 7/15 | C) 8/15 | D) 1/5**
    - (C) **[1]**
- **Compartment 2025 · 65/B/S · Q38(ii) (VI paper) [2]: If they all try independently, find the probability that : (ii) at least one of them hits the target. *[note: given above this part in the paper: P(A hits) = 4/5; P(B hits) = 3/4; P(C hits) = 2/3; independent tries]***
    - (ii) Probability that atleast one of them hits the target = 1 - Probability that none of them hits the target = 1 - (1/5) x (1/4) x (1/3) **[1]**
    - = 1 - 1/60 = 59/60 **[1]**
- **Board 2024 · 65/B · Q18 (VI paper) [1]: The probabilities of A, B and C solving a problem are 1/3, 1/5 and 1/6 respectively. The probability that the problem is solved, is : — A) 4/9 | B) 5/9 | C) 1/90 | D) 1/3**
    - (B) **[1]**
- **Board 2024 · 65/B · Q38(i) (VI paper) [1]: (i) Find the probability that all three players miss the target. *[note: given above this part in the paper: player A hits a target 4 times in 5 shots, B 3 times in 4, C 2 times in 3]***
    - (i) P(all will miss the target) = (1/5)(1/4)(1/3) = 1/60 **[1]**
- **Board 2024 · 65/B · Q38(ii) (VI paper) [1]: (ii) Find the probability that all of them hit the target. *[note: given above this part in the paper: player A hits a target 4 times in 5 shots, B 3 times in 4, C 2 times in 3, as in the passage]***
    - (ii) P(all hit the target) = (4/5)(3/4)(2/3) = 2/5 **[1]**
- **Board 2023 · 65/5/1 · Q18 [1]: Five fair coins are tossed simultaneously. The probability of the events that atleast (sic) one head comes up is — A) 27/32 | B) 5/32 | C) 31/32 | D) 1/32** (also in 1 other set)
    - (c) **[1]**
- **Board 2022 (Term 2) · 65/2/1 · Q5 [2]: Probabilities of A and B solving a specific problem are 2/3 and 3/5, respectively. If both of them try independently to solve the problem, then find the probability that the problem is solved.** (also in 2 other sets)
    - P(Problem is solved) = 1 - P(Problem not solved) = 1 - P(A') P(B') *[note: printed A and B with bars]* **[1]**
    - = 1 - (1/3).(2/5) = 13/15 **[1]**
- **Board 2022 (Term 2) · 65/2/1 · Q14(b) [2]: (b) Find the probability of getting at least one head in three tosses of such a coin. *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (b) S = {HHH, HHT, HTH, HTT, THH, THT, TTH, TTT}; P(at least one head) = 1 - P(no head) **[1]**
    - = 1 - 1/8 = 7/8 **[1]**
- **Board 2022 (Term 2) · 65/3/1 · Q6B [2]: The probability that A hits the target is 1/3 and the probability that B hits it, is 2/5. If both try to hit the target independently, find the probability that the target is hit.** (also in 2 other sets)
    - E_1 = A hits the target; E_2 = B hits the target; P(target is hit) = 1 - P(target is not hit) (the lines for E_1 and E_2 carry no mark of their own) **[1]**
    - = 1 - (2/3 . 3/5) = 3/5 **[1]**
- **Board 2022 (Term 2) · 65/4/1 · Q14(b) [2]: If both of them hit the Archery target, then find the probability that (b) both of them earn 10 points. *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (b) P(A n B) = P(A) P(B) = 0.8 x 0.9 **[1]**
    - = 0.72 **[1]**
- **Board 2022 (Term 2) · 65/5/1 · Q6B [2]: (b) A box B_1 contains 1 white ball and 3 red balls. Another box B_2 contains 2 white balls and 3 red balls. If one ball is drawn at random from each of the boxes B_1 and B_2, then find the probability that the two balls drawn are of the same colour.** (also in 2 other sets)
    - P*[note: both balls drawn are of same colour]* = P(both white) + P(both red) **[1]**
    - = 1/4 x 2/5 + 3/4 x 3/5 = 11/20 **[1]**

## 13. Exactly one, exactly two, at most one: add the separate cases (§13.4)

- **Board 2026 · 65/1/1 · Q37(iii) [1]: (iii) In another jackpot, Rohan also bought a ticket having a prize money of Rs 5,00,000. The chances of winning the jackpot are 1 in 1,00,000. Find the probability that on exactly one of tickets he wins the jackpot. *[note: given above this part in the paper: one first prize Rs 3,00,000; two second prizes Rs 2,00,000 each; three third prizes Rs 50,000 each; 1,00,000 tickets sold at Rs 100 each (fund Rs 1,00,00,000); Rohan bought one ticket; another jackpot: ticket with prize money Rs 5,00,000, chance of winning 1 in 1,00,000]* *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - P(Exactly on one of the tickets Rohan wins the jackpot) = P[(He wins first and he loses second) or (He loses first and wins second)] = (6/100000) * (99999/100000) + (99994/100000) * (1/100000) = 699988/1e10 or 174997/2500000000 **[1]**
- **Board 2026 · 65/3/1 · Q31(i) [1.5]: A survey was conducted on the patients who have undergone knee replacement surgeries. [figure] It was found that, Robotic Knee replacement surgeries have 90% success rate. On a particular day, robotic surgery was performed on three patients, A, B and C, one after the other. Assuming that the success and failure of each surgery is independent of each other, find the probability that : (i) exactly one surgery is successful, *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - P(success) = 9/10 and P(not success) = 1/10 **[0.5]**
    - (i) Probability that exactly one surgery is successful = (9/10) * (1/10) * (1/10) * 3 = 27/1000 **[1]**
- **Board 2026 · 65/3/1 · Q31(ii) [1.5]: A survey was conducted on the patients who have undergone knee replacement surgeries. [figure] It was found that, Robotic Knee replacement surgeries have 90% success rate. On a particular day, robotic surgery was performed on three patients, A, B and C, one after the other. Assuming that the success and failure of each surgery is independent of each other, find the probability that : (ii) at most two surgeries are successful. *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (ii) Probability that all three surgeries are successful = (9/10) * (9/10) * (9/10) = 729/1000 **[1]**
    - Probability that at most two surgeries are successful = 1 - 729/1000 = 271/1000 **[0.5]**
- **Board 2026 · 65/B · Q38(ii) (VI paper) [1]: (ii) One ball is drawn at random from each of the two bags. Find the probability of getting one red and one black ball. *[note: given above this part in the paper: Bag I: 5 red and 6 black balls; Bag II: 3 red and 4 black balls; one ball drawn at random from each bag]***
    - (ii) P(One red and one black ball) = P(RB or BR) = (5/11) . (4/7) + (6/11) . (3/7) = 38/77 **[1]**
- **Compartment 2025 · 65/B/S · Q38(i) (VI paper) [2]: If they all try independently, find the probability that : (i) exactly two of them hit the target. *[note: given above this part in the paper: P(A hits) = 4/5; P(B hits) = 3/4; P(C hits) = 2/3; independent tries]***
    - Let the events be A: Player A can hit the target, B: Player B can hit the target, C: Player C can hit the target. Then P(A) = 4/5, P(B) = 3/4, P(C) = 2/3 and P(A') = 1/5, P(B') = 1/4, P(C') = 1/3. (i) Probability that exactly two of them hit the target = P(A)P(B)P(C') + P(A)P(B')P(C) + P(A')P(B)P(C) = (4/5) x (3/4) x (1/3) + (4/5) x (1/4) x (2/3) + (1/5) x (3/4) x (2/3) **[1.5]**
    - = 1/5 + 2/15 + 1/10 = 13/30 **[0.5]**
- **Compartment 2025 · 65/S/1 · Q18 [1]: A coin is tossed three times. The probability of getting at least two heads is : — A) 1/2 | B) 3/8 | C) 1/8 | D) 1/4** (also in 2 other sets)
    - (A) **[1]**
- **Compartment 2025 · 65/S/1 · Q31A [3]: (a) Four students of class XII are given a problem to solve independently. Their chances of solving the problem respectively are 1/2, 1/3, 2/3 and 1/5. Find the probability that at most one of them will solve the problem.** (also in 2 other sets)
    - P(at most one of them will solve the problem) = P(none of them solves the problem) + P(only one of them solves the problem) = ((1/2) x (2/3) x (1/3) x (4/5)) + ((1/2) x (2/3) x (1/3) x (4/5) + (1/2) x (1/3) x (1/3) x (4/5) + (1/2) x (2/3) x (2/3) x (4/5) + (1/2) x (2/3) x (1/3) x (1/5)) **[2.5]**
    - = 19/45 **[0.5]**
- **Board 2024 · 65/B · Q38A(iii) (VI paper) [2]: (iii) (a) Find the probability that only one of them hits the target. *[note: given above this part in the paper: player A hits a target 4 times in 5 shots, B 3 times in 4, C 2 times in 3, as in the passage]***
    - (iii)(a) P(only one hit the target) = (4/5)(1/4)(1/3) + (1/5)(3/4)(1/3) + (1/5)(1/4)(2/3) **[1.5]**
    - = 4/60 + 3/60 + 2/60 = 9/60 = 3/20 **[0.5]**
- **Board 2024 · 65/B · Q38B(iii) (VI paper) [2]: (iii) (b) Find the probability that exactly two of them hit the target. *[note: given above this part in the paper: player A hits a target 4 times in 5 shots, B 3 times in 4, C 2 times in 3, as in the passage]***
    - (iii)(b) P(Exactly two hits) = (4/5)(3/4)(1/3) + (1/5)(3/4)(2/3) + (4/5)(1/4)(2/3) **[1.5]**
    - = 12/60 + 6/60 + 8/60 = 26/60 = 13/30 **[0.5]**
- **Board 2023 · 65/1/3 · Q3 [1]: Ashima can hit a target 2 out of 3 times. She tried to hit the target twice. The probability that she missed the target exactly once is — A) 2/3 | B) 1/3 | C) 4/9 | D) 1/9**
    - (c) **[1]**
- **Board 2022 (Term 2) · 65/4/1 · Q14(a) [2]: If both of them hit the Archery target, then find the probability that (a) exactly one of them earns 10 points. *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - P(A) = 0.8, P(B) = 0.9; (a) P(exactly one of them earns 10 points) = P(A) P(B-bar) + P(A-bar) P(B) = 0.8 x 0.1 + 0.2 x 0.9 *[note: the 1½ is printed beside the products; the lines above carry no mark of their own]* **[1.5]**
    - = 0.26 **[0.5]**

## 14. Find an unknown probability of independent events (§13.4)

- **SQP 2026-27 · Q18 [1]: A and B are two independent events such that P(A) = 1/6, P(B) = k. If the probability of occurrence of exactly one of them is 1/3, then find the value of k. — A) 1/4 | B) 2/3 | C) 3/4 | D) 5/6**
    - (A) **[1]**
- **Board 2026 · 65/3/1 · Q18 [1]: If E and F are two independent events such that P(E) = 3/10, P(E U F) = 1/2, then P(E|F) - P(F|E) is equal to — A) 2/7 | B) 3/35 | C) 1/70 | D) 1/7** (also in 2 other sets)
    - (C) **[1]**
- **Compartment 2026 · 65/7/1 · Q18 [1]: If A and B are independent events such that P(A) = 0.45 and P(A U B) = 0.5, then P(B) is equal to : — A) 1/29 | B) 10/11 | C) 10/29 | D) 1/11**
    - (D) **[1]**
- **Board 2025 · 65/B · Q31B (VI paper) [3]: (b) If E and F are two independent events with P(E) = p, P(F) = 2p and P(exactly one of E, F) = 5/9, then find the value of p.**
    - (b) P(E u F) = P(E) + P(F) - P(E n F) = p + 2p - p x 2p **[1]**
    - P(E u F) = P(exactly one of E, F) + P(E n F) = 5/9 + p x 2p **[1]**
    - => 3p - 2p^2 = 5/9 + 2p^2 => 36p^2 - 27p + 5 = 0 => (3p - 1)(12p - 5) = 0 => p = 1/3 or 5/12 **[1]**
- **Board 2023 · 65/1/1 · Q30B [3]: (b) A and B are independent events such that P(A n bar(B)) = 1/4 and P(bar(A) n B) = 1/6. Find P(A) and P(B).** (also in 2 other sets)
    - (b) P(A) P(bar(B)) = 1/4, P(bar(A)) P(B) = 1/6 **[0.5]**
    - Let P(A) = x, P(B) = y; x(1 - y) = 1/4, (1 - x)y = 1/6 => x - y = 1/12; eliminating y, we get 12x^2 - 13x + 3 = 0 *[note: the first equations of this line are printed with no mark of their own]* **[1]**
    - gives x = 1/3, 3/4 **[1]**
    - P(A) = 1/3 => P(B) = 1/4; P(A) = 3/4 => P(B) = 2/3 **[0.5]**
- **Board 2023 · 65/3/3 · Q5 [1]: X and Y are independent events such that P(X n Y-bar) = 2/5 and P(X) = 3/5. Then P(Y) is equal to : — A) 2/3 | B) 2/5 | C) 1/3 | D) 1/5**
    - (c) **[1]**
- **Board 2023 · 65/4/3 · Q17 [1]: The events E and F are independent. If P(E) = 0.3 and P(E U F) = 0.5, then P(E/F) - P(F/E) equals : — A) 1/7 | B) 2/7 | C) 3/35 | D) 1/70**
    - (d) **[1]**

## 15. Two players take turns until one wins: an infinite geometric series (§13.4)

- **Board 2023 · 65/2/1 · Q30B [3]: (b) A and B throw a die alternately till one of them gets a '6' and wins the game. Find their respective probabilities of wining (sic), if A starts the game first.** (also in 1 other set)
    - Or: (b) P(getting a six) = 1/6; P(not getting a six) = 5/6 *[note: printed ½ + ½ in one cell; this row P(getting a six) = 1/6]* **[0.5]**
    - Or: (b) P(getting a six) = 1/6; P(not getting a six) = 5/6 *[note: printed ½ + ½ in one cell; this row P(not getting a six) = 5/6]* **[0.5]**
    - P(A wins) = 1/6 + (5/6)^2 . 1/6 + (5/6)^4 . 1/6 + ... = (1/6)/(1 - 25/36) = 6/11 **[1.5]**
    - P(B wins) = 1 - P(A wins) = 1 - 6/11 = 5/11 **[0.5]**

## 16. Name the events E₁, E₂, … of a case and write their probabilities (§13.5.1)

- **Board 2026 · 65/3/1 · Q37(i) [1]: (i) Find the probability that a student selected at random is a regular student. *[note: given above this part in the paper: 40% of students appearing were dropouts, the rest regular students of class XII; 5% of dropouts qualify; 10% of regular students qualify]* *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (i) Probability that a student selected at random is a regular student = 3/5 **[1]**
- **Board 2024 · 65/5/1 · Q38(i) [1]: (i) Let E_1 and E_2 respectively denote the event of customer paying or not paying the first month bill in time. Find P(E_1), P(E_2). *[note: given above this part in the paper: 70% of customers pay the first month bill in time; P(pay in time next month | paid in time) = 0.8; P(pay in time next month | not paid in time) = 0.4; E_1, E_2 the events of paying or not paying the first month bill in time]*** (also in 2 other sets)
    - (i) P(E_1) = 7/10 = 0.7, P(E_2) = 3/10 = 0.3 **[1]**

## 17. Theorem of total probability: P(A) = P(E₁)P(A|E₁) + P(E₂)P(A|E₂) + … (§13.5.2)

- **SQP 2026-27 · Q35(i) [3.5]: A fitness app syncs with four types of smartwatches: Alpha, Beta, Gamma and Delta. 45% of the users use Alpha, 30% use Beta, 15% use Gamma and 10% use Delta. Due to device errors, the probabilities of getting a false heart-rate alert from the Alpha, Beta, Gamma and Delta smartwatches are respectively 0.01, 0.02, 0.05, and 0.01. Based on the given information, answer the following questions: (i) Find the probability that a randomly selected user gets a false alert.**
    - *[note: shared set-up printed before (i)]* Events E_1, E_2, E_3, E_4: user uses Alpha, Beta, Gamma, Delta smartwatch; A: user gets a false heart-rate alert; {E_1, E_2, E_3, E_4} is a partition of the sample space; then P(E_1) = 0.45, P(E_2) = 0.3, P(E_3) = 0.15, P(E_4) = 0.1 **[1]**
    - *[note: shared set-up printed before (i)]* Now P(A|E_1) = 0.01, P(A|E_2) = 0.02, P(A|E_3) = 0.05, P(A|E_4) = 0.01 **[1]**
    - (i) By Theorem of Total Probability, P(A) = P(E_1)P(A|E_1) + P(E_2)P(A|E_2) + P(E_3)P(A|E_3) + P(E_4)P(A|E_4) = 0.45 x 0.01 + 0.3 x 0.02 + 0.15 x 0.05 + 0.1 x 0.01 = 0.0045 + 0.006 + 0.0075 + 0.001 = 0.019 **[1.5]**
- **Board 2026 · 65/1/1 · Q31A [3]: Out of two bags, bag I contains 3 red and 4 white balls and bag II contains 8 red and 6 white balls. A die is thrown. If it shows a number less than 3 then a ball is drawn at random from bag I, otherwise a ball is drawn at random from bag II. Find the probability that the ball drawn from one of the bags is a red ball.** (also in 2 other sets)
    - Let E_1: the number appearing on the die < 3; E_2: the number appearing on the die >= 3; A: red ball is drawn **[0.5]**
    - P(E_1) = 2/6, P(A/E_1) = 3/7, P(E_2) = 4/6, P(A/E_2) = 8/14 **[1]**
    - The required probability = P(A) = P(E_1)P(A/E_1) + P(E_2)P(A/E_2) = (2/6) * (3/7) + (4/6) * (8/14) **[1]**
    - = 11/21 **[0.5]**
- **Board 2026 · 65/4/1 · Q31 [3]: In a school, the probability of holding a debate competition is 1/3 and that of a quiz competition is 2/3. In the two participating teams, A has 4 girls and 6 boys and B has 7 girls and 3 boys. If a debate competition is held, the students are selected from team A and for the quiz competition they are selected from team B. If only two students are to be chosen from the teams, then find the probability that one will be a girl and the other a boy.** (also in 2 other sets)
    - Let D be the event a debate competition is held, Q be the event a quiz competition is held and E be the event that one girl & one boy are chosen. P(E | D) = 2 x (4/10) x (6/9) = 8/15, P(E | Q) = 2 x (7/10) x (3/9) = 7/15 *[note: printed 1+1 in one cell; this row P(E | D)]* **[1]**
    - P(E | D) = 2 x (4/10) x (6/9) = 8/15, P(E | Q) = 2 x (7/10) x (3/9) = 7/15 *[note: printed 1+1 in one cell; this row P(E | Q)]* **[1]**
    - Now, P(E) = (1/3) x (8/15) + (2/3) x (7/15) = 22/45 **[1]**
- **Board 2026 · 65/4/1 · Q38(i) [2]: (i) What is the probability that he selects a red cap ? *[note: given above this part in the paper: Box I: 30 red caps; Box II: 20 red and 10 green caps; Box III: 30 green caps; probability that Box i is selected and a cap picked out is i/6, i = 1, 2, 3; a person selects a cap]*** (also in 2 other sets)
    - (i) Let B_1, B_2 & B_3 be the event that box I, box II and box III selected respectively. P(B_1) = 1/6, P(B_2) = 2/6, P(B_3) = 3/6 **[1]**
    - Now, P(selecting a red cap) = (1/6) x 1 + (2/6) x (2/3) + (3/6) x 0 = 7/18 **[1]**
- **Board 2026 · 65/5/1 · Q37(ii) [1]: Find the probability that : (ii) If a person is chosen randomly, he/she will be protected from the infection. *[note: given above this part in the paper: vaccines A_1, A_2, A_3 given to 25%, 35%, 40% of the population; probabilities of protection 60%, 55%, 50% respectively]*** (also in 2 other sets)
    - (ii) P (Person is protected from infection) = (25/100).(60/100) + (35/100).(55/100) + (40/100).(50/100) **[0.5]**
    - = 5425/10000 or 0.5425 **[0.5]**
- **Board 2025 · 65/B · Q37(i) (VI paper) [2]: (i) Find the probability that a student selected at random is unable to get good marks in the final examination. *[note: given above this part in the paper: 60 students: 6 in category A, 26 in category B, the rest in category C; P(unable to get good marks | A) = 0.002, P(unable | B) = 0.02, P(unable | C) = 0.20]***
    - Let G be an event that student is not able to get good marks. We have P(A) = 6/60, P(G|A) = 0.002, P(B) = 26/60, P(G|B) = 0.02, P(C) = 28/60, P(G|C) = 0.20; (i) P(G) = P(A)P(G|A) + P(B)P(G|B) + P(C)P(G|C) = (6/60) x 0.002 + (26/60) x 0.02 + (28/60) x 0.2 **[1.5]**
    - = 511/5000 **[0.5]**
- **Board 2024 · 65/5/1 · Q38A(iii) [2]: (iii) Find the probability of customer paying second month's bill in time. *[note: given above this part in the paper: 70% of customers pay the first month bill in time; P(pay in time next month | paid in time) = 0.8; P(pay in time next month | not paid in time) = 0.4]*** (also in 2 other sets)
    - (iii) P(A) = P(E_1) . P(A|E_1) + P(E_2) . P(A|E_2) = 0.7 x 0.8 + 0.3 x 0.4 = 0.68 or 17/25 **[2]**
- **Compartment 2023 · 65/B/C · Q38(i) (VI paper) [2]: (i) What is the probability of a randomly chosen seed to germinate ? *[note: given above this part in the paper: seeds A_1, A_2, A_3 in proportion 4 : 4 : 2; germination rates 45%, 60%, 35%, as in the passage]***
    - (i) Probability of randomly chosen seed to germinate = (4/10) x (45/100) + (4/10) x (60/100) + (2/10) x (35/100) == 0.49 *[note: sic; the equals sign printed twice; value 0.49 correct]* **[2]**
- **Board 2022 (Term 2) · 65/3/1 · Q14(a) [2]: (a) Calculate the probability that a randomly chosen seed will germinate; *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - *[note: shared set-up printed before (a); the scheme marks Q14 as 0.5 + 0.5 + 0.5 for the set-up, 1 + 0.5 for (a) and 0.5 + 0.5 for (b), total 4, against the 2 + 2 printed beside (a) and (b)]* E_1: Seed is of type A_1; E_2: Seed is of type A_2; E_3: Seed is of type A_3; A: Seed germinates (one bracket for the four lines) **[0.5]**
    - *[note: shared set-up printed before (a)]* P(E_1) = 4/10, P(E_2) = 4/10, P(E_3) = 2/10 **[0.5]**
    - *[note: shared set-up printed before (a)]* P(A|E_1) = 45/100, P(A|E_2) = 60/100, P(A|E_3) = 35/100 **[0.5]**
    - (a) P(A) = P(E_1)P(A|E_1) + P(E_2)P(A|E_2) + P(E_3)P(A|E_3) = 4/10 x 45/100 + 4/10 x 60/100 + 2/10 x 35/100 **[1]**
    - = (180 + 240 + 70)/1000 = 490/1000 = 49/100 **[0.5]**
- **Board 2022 (Term 2) · 65/4/2 · Q6 [2]: There are two bags. Bag I contains 1 red and 3 white balls, and Bag II contains 3 red and 5 white balls. A bag is selected at random and a ball is drawn from it. Find the probability that the ball so drawn is red in colour.**
    - E_1: Bag 1 is selected; E_2: Bag 2 is selected; A: Ball drawn is red in colour (one bracket for the three lines) **[0.5]**
    - P(A) = P(E_1) P(A|E_1) + P(E_2) P(A|E_2) = 1/2 x 1/4 + 1/2 x 3/8 *[note: the 1 is printed beside the numbers; the formula line above them carries no mark of its own]* **[1]**
    - = 5/16 **[0.5]**
- **Board 2022 (Term 2) · 65/B/5 · Q14(a) [2]: (a) One person, from the population, is taken at random and given the test. Find the probability of his getting a positive test result.**
    - *[note: shared set-up printed before (a); the scheme marks Q14 as 1 + 0.5 + 0.5 for the set-up, 0.5 + 0.5 for (a) and 0.5 + 0.5 for (b), total 4, against the 2 + 2 the paper prints beside (a) and (b)]* Let E_1: person has the disease; E_2: person does not have the disease; A: getting a +ve test report (one bracket for the three lines) **[1]**
    - *[note: shared set-up printed before (a)]* P(E_1) = 2/1000, P(E_2) = 998/1000 **[0.5]**
    - *[note: shared set-up printed before (a)]* P(A|E_1) = 98/100, P(A|E_2) = 4/1000 **[0.5]**
    - (a) P(A) = P(E_1)P(A|E_1) + P(E_2)P(A|E_2) = 2/1000 x 98/100 + 998/1000 x 4/1000 = 5952/1000000 *[note: printed ½ + ½ in one cell, beside the substituted line; this row the substitution in the formula]* **[0.5]**
    - (a) P(A) = P(E_1)P(A|E_1) + P(E_2)P(A|E_2) = 2/1000 x 98/100 + 998/1000 x 4/1000 = 5952/1000000 *[note: printed ½ + ½ in one cell, beside the substituted line; this row the value]* **[0.5]**
- **Compartment 2022 · 65/B/6 · Q14(a) (VI paper) [2]: (a) Find the probability that the selected student has an IQ more than 150.**
    - E_1: the selected student is a boy; E_2: the selected student is a girl; A: the student has an IQ more than 150 **[0.5]**
    - P(A) = P(E_1) P(A|E_1) + P(E_2) P(A|E_2) = 60/100 x 5/100 + 40/100 x 10/100 **[1]**
    - = 7/100 or 0.07 **[0.5]**

## 18. Total probability when balls are moved from one bag to another first (§13.5.2)

- **Board 2026 · 65/B · Q38A(iii) (VI paper) [2]: (iii) (a) One ball is transferred from Bag I to Bag II and then a ball is drawn from Bag II. Find the probability of getting a red ball. *[note: given above this part in the paper: Bag I: 5 red and 6 black balls; Bag II: 3 red and 4 black balls; one ball transferred from Bag I to Bag II, then one ball drawn from Bag II]***
    - (iii)(a) P(Red from II bag) = P(RR) + P(BR) = (5/11) . (4/8) + (6/11) . (3/8) = 38/88 = 19/44 **[2]**
- **Board 2026 · 65/B · Q38B(iii) (VI paper) [2]: (iii) (b) One ball is transferred from Bag I to Bag II and then a ball is drawn from Bag II. Find the probability of getting a black ball. *[note: given above this part in the paper: Bag I: 5 red and 6 black balls; Bag II: 3 red and 4 black balls; one ball transferred from Bag I to Bag II, then one ball drawn from Bag II]***
    - (iii)(b) P(Black from II bag) = P(RB) + P(BB) = (5/11) . (4/8) + (6/11) . (5/8) = 50/88 = 25/44 **[2]**
- **Board 2024 · 65/5/2 · Q31 [3]: Bag I contains 3 red and 4 black balls, Bag II contains 5 red and 2 black balls. Two balls are transferred at random from Bag I to Bag II and then a ball is drawn at random from Bag II. Find the probability that the drawn ball is red in colour.**
    - E_1: Two Balls transferred from Bag I are Red. E_2: Two Balls transferred from Bag I are Black. E_3: Two Balls transferred from Bag I are Red and Black. A: Ball drawn from Bag II is Red *[note: one ½ printed level with the E_2 and E_3 lines]* **[0.5]**
    - P(E_1) = 1/7, P(E_2) = 2/7, P(E_3) = 4/7, P(A|E_1) = 7/9, P(A|E_2) = 5/9, P(A|E_3) = 6/9 **[1.5]**
    - P(A) = (1/7).(7/9) + (2/7).(5/9) + (4/7).(6/9) = 41/63 **[1]**
- **Compartment 2022 · 65/6/1 · Q4 [2]: One bag contains 4 white and 5 black balls. Another bag contains 6 white and 7 black balls. A ball, drawn at random, is transferred from the first bag to the second bag and then a ball is drawn at random from the second bag. Find the probability that the ball drawn is white.** (also in 2 other sets)
    - Case I: White ball is transferred from bag I to bag II; P(white ball from bag II) = 4/9 x 7/14 **[0.5]**
    - Case II: Black ball is transferred from bag I to bag II; P(white ball from bag II) = 5/9 x 6/14 **[0.5]**
    - Total Probability = 4/9 x 7/14 + 5/9 x 6/14 **[0.5]**
    - = 29/63 **[0.5]**

## 19. Bayes' theorem: the probability of a cause, P(E₁|A) (§13.5.2)

- **SQP 2026-27 · Q35(ii) [1.5]: A fitness app syncs with four types of smartwatches: Alpha, Beta, Gamma and Delta. 45% of the users use Alpha, 30% use Beta, 15% use Gamma and 10% use Delta. Due to device errors, the probabilities of getting a false heart-rate alert from the Alpha, Beta, Gamma and Delta smartwatches are respectively 0.01, 0.02, 0.05, and 0.01. Based on the given information, answer the following questions: (ii) If a false alert occurs, what is the probability that it came from a Beta smartwatch?**
    - (ii) By Bayes Theorem, P(E_2|A) = P(E_2)P(A|E_2)/(P(E_1)P(A|E_1) + P(E_2)P(A|E_2) + P(E_3)P(A|E_3) + P(E_4)P(A|E_4)) = (0.3 x 0.02)/0.019 = 0.006/0.019 = 6/19 **[1.5]**
- **Board 2026 · 65/3/1 · Q37A(iii) [2]: (iii) (a) A student selected at random qualified the examination. Find the probability that student is not a dropout. *[note: given above this part in the paper: 40% of students appearing were dropouts, the rest regular students of class XII; 5% of dropouts qualify; 10% of regular students qualify]* *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (iii)(a) Let A: The student has qualified the examination. E_1: The student appearing in the examination is dropout. E_2: The student is regular. Using Bayes' Theorem, *[note: the 1.5 is printed at the foot of p18, below this line; the formula opens p19]* **[1.5]**
    - P(E_1'/A) = P(E_2/A) = ((60/100) * (10/100))/((40/100) * (5/100) + (60/100) * (10/100)) = 3/4 **[0.5]**
- **Board 2026 · 65/3/1 · Q37B(iii) [2]: (iii) (b) A student selected at random did not qualify the examination. Find the probability that the student was a regular student. *[note: given above this part in the paper: 40% of students appearing were dropouts, the rest regular students of class XII; 5% of dropouts qualify; 10% of regular students qualify]* *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - (iii)(b) P(E_2/A') = ((60/100) * (90/100))/((40/100) * (95/100) + (60/100) * (90/100)) **[1.5]**
    - = 27/46 **[0.5]**
- **Board 2026 · 65/4/1 · Q38(ii) [2]: (ii) If he selects a green cap, what is the probability that the cap has come from Box II ? *[note: given above this part in the paper: Box I: 30 red caps; Box II: 20 red and 10 green caps; Box III: 30 green caps; probability that Box i is selected and a cap picked out is i/6, i = 1, 2, 3; a person selects a cap; the cap selected is green]*** (also in 2 other sets)
    - (ii) P(selecting a green cap) = 1 - 7/18 = 11/18 **[1]**
    - Now, P(B_2/Green cap) = ((2/6) x (1/3))/(11/18) = 2/11 **[1]**
- **Board 2026 · 65/5/1 · Q37A(iii) [2]: Find the probability that : (iii) (a) The person was given Vaccine A_1, given that the randomly chosen person is infected. *[note: given above this part in the paper: vaccines A_1, A_2, A_3 given to 25%, 35%, 40% of the population; probabilities of protection 60%, 55%, 50% respectively]*** (also in 2 other sets)
    - (iii) (a) P (A_1/person is infected) = ((25/100).(40/100))/((25/100).(40/100) + (35/100).(45/100) + (40/100).(50/100)) **[1.5]**
    - = 1000/4575 or 40/183 **[0.5]**
- **Board 2026 · 65/5/1 · Q37B(iii) [2]: Find the probability that : (iii) (b) The person was given Vaccine A_3, given that the randomly chosen person is not infected. *[note: given above this part in the paper: vaccines A_1, A_2, A_3 given to 25%, 35%, 40% of the population; probabilities of protection 60%, 55%, 50% respectively]*** (also in 2 other sets)
    - (iii) (b) P(A_3/person is not infected) = ((40/100).(50/100))/((25/100).(60/100) + (35/100).(55/100) + (40/100).(50/100)) **[1.5]**
    - = 2000/5425 or 80/217 **[0.5]**
- **Compartment 2026 · 65/7/1 · Q38(i) [2]: (i) If the building constructed was found to be strong, then what is the probability that the construction contract was given to the company X ? *[note: given above this part in the paper: P(X) = 1/3, P(Y) = 2/9, P(Z) = 4/9 (selection of companies X, Y, Z); chances of poor construction quality 20%, 40%, 30% respectively, as in the passage; building found strong]*** (also in 2 other sets)
    - (i) P(strong construction quality) = (1/3) x (80/100) + (2/9) x (60/100) + (4/9) x (70/100) = 640/900 **[1]**
    - So, P(Construction Contract to X / strong construction quality) = (240/900)/(640/900) = 3/8 **[1]**
- **Compartment 2026 · 65/7/1 · Q38(ii) [2]: (ii) If a part of the newly constructed building falls off, then what is the probability that it was due to the selection of company Y or Z ? *[note: given above this part in the paper: P(X) = 1/3, P(Y) = 2/9, P(Z) = 4/9 (selection of companies X, Y, Z); chances of poor construction quality 20%, 40%, 30% respectively, as in the passage; a part of the newly constructed building falls off]*** (also in 2 other sets)
    - (ii) P(Defective construction quality) = (1/3) x (20/100) + (2/9) x (40/100) + (4/9) x (30/100) = 260/900 **[1]**
    - So, P(Construction Contract to Y or Z / strong construction quality) *[note: sic; Construction Contract to Y or Z / Defective construction quality]* = 1 - (60/900)/(260/900) = 10/13 **[1]**
- **Board 2025 · 65/B · Q37(ii) (VI paper) [2]: (ii) A student selected at random was found to be one who could not get good marks in the final examination. Find the probability, that this student is NOT of category A. *[note: given above this part in the paper: 60 students: 6 in category A, 26 in category B, the rest in category C; P(unable to get good marks | A) = 0.002, P(unable | B) = 0.02, P(unable | C) = 0.20; the student selected could not get good marks]***
    - (ii) 1 - P(A|G) = 1 - P(A)P(G|A)/(P(A)P(G|A) + P(B)P(G|B) + P(C)P(G|C)) = 1 - ((1/10) x 0.002)/(511/5000) **[1.5]**
    - = 1 - 1/511 = 510/511 **[0.5]**
- **Board 2024 · 65/5/1 · Q38B(iii) [2]: (iii) Find the probability of customer paying first month's bill in time if it is found that customer has paid the second month's bill in time. *[note: given above this part in the paper: 70% of customers pay the first month bill in time; P(pay in time next month | paid in time) = 0.8; P(pay in time next month | not paid in time) = 0.4]*** (also in 2 other sets)
    - (iii) P(A) = P(E_1) . P(A|E_1)/(P(E_1) . P(A|E_1) + P(E_2) . P(A|E_2)) = 14/17 *[note: sic; the left side is P(E_1|A) = 0.56/0.68 = 14/17]* **[2]**
- **Compartment 2024 · 65/S/1 · Q31 [3]: It is known that 20% of the students in a school have above 90% attendance and 80% of the students are irregular. Past year results show that 80% of students who have above 90% attendance and 20% of irregular students get 'A' grade in their annual examination. At the end of a year, a student is chosen at random from the school and is found to have an 'A' grade. What is the probability that the student is irregular ?** (also in 2 other sets)
    - Let B : Student getting 'A' grade; E_1 : Student having above 90% attendance; E_2 : Student being irregular *[note: printed ½ with a brace over these lines]* **[0.5]**
    - P(E_1) = 20/100; P(E_2) = 80/100; P(B|E_1) = 80/100; P(B|E_2) = 20/100 **[1.5]**
    - P(E_2|B) = P(E_2) P(B|E_2)/(P(E_1) P(B|E_1) + P(E_2) P(B|E_2)) = (0.8 x 0.2)/(0.2 x 0.8 + 0.8 x 0.2) = 1/2 *[note: printed ½ + ½ in one cell beside the last line]* **[0.5 + 0.5]**
- **Board 2023 · 65/3/1 · Q31B [3]: (b) There are two coins. One of them is a biased coin such that P (head) : P (tail) is 1 : 3 and the other coin is a fair coin. A coin is selected at random and tossed once. If the coin showed head, then find the probability that it is a biased coin.** (also in 2 other sets)
    - Or: (b) E_1 = Biased coin is selected => P(E_1) = 1/2; E_2 = Fair coin is selected => P(E_2) = 1/2 *[note: ½ beside the bracketed pair]* **[0.5]**
    - A = Head appeared on tossing a selected coin. P(A/E_1) = 1/4, P(A/E_2) = 1/2 *[note: the first line is printed with no mark of its own]* **[1]**
    - By Bayes' Theorem P(E_1/A) = P(E_1) P(A/E_1)/(P(E_1) P(A/E_1) + P(E_2) P(A/E_2)) = ((1/2) . (1/4))/((1/2) . (1/4) + (1/2) . (1/2)) *[note: the theorem line is printed with no mark of its own]* **[1]**
    - = 1/3 **[0.5]**
- **Compartment 2023 · 65/B/C · Q38(ii) (VI paper) [2]: (ii) What is the probability that the randomly selected seed is of type A_1, given that it germinates ? *[note: given above this part in the paper: seeds A_1, A_2, A_3 in proportion 4 : 4 : 2; germination rates 45%, 60%, 35%, as in the passage]***
    - (ii) Probability that the randomly selected seed is of type A_1, given that it germinates = ((4/10) x (45/100))/(490/1000) = 18/49 **[2]**
- **Compartment 2023 · 65/C/1 · Q28A [3]: (a) Out of two bags, bag A contains 2 white and 3 red balls and bag B contains 4 white and 5 red balls. One ball is drawn at random from one of the bags and is found to be red. Find the probability that it was drawn from bag B.** (also in 2 other sets)
    - (a) Let E_1 : event of choosing bag A, E_2 : event of choosing bag B, A : red ball is found **[0.5]**
    - here, P(E_1) = P(E_2) = 1/2; P(A|E_1) = 3/5, P(A|E_2) = 5/9 **[1]**
    - P(E_2|A) = P(E_2) P(A|E_2)/(P(E_1) P(A|E_1) + P(E_2) P(A|E_2)) = ((5/9) x (1/2))/((3/5) x (1/2) + (5/9) x (1/2)) = 25/52 *[note: the formula line is printed with no mark of its own; printed 1 + ½ in one cell; this row 1]* **[1]**
    - P(E_2|A) = P(E_2) P(A|E_2)/(P(E_1) P(A|E_1) + P(E_2) P(A|E_2)) = ((5/9) x (1/2))/((3/5) x (1/2) + (5/9) x (1/2)) = 25/52 *[note: the formula line is printed with no mark of its own; printed 1 + ½ in one cell; this row ½]* **[0.5]**
- **Board 2022 (Term 2) · 65/3/1 · Q14(b) [2]: (b) Calculate the probability that the seed is of type A2, given that a randomly chosen seed germinates. *(figure in the paper: ask the instructor)*** (also in 2 other sets)
    - *[note: the set-up of 1.5 printed before (a) serves (b) too and is recorded on -Q14-a, so (b) shows 1 of its printed 2]* (b) P(E_2/A) = P(E_2)P(A|E_2)/P(A) = ((4/10) x (60/100))/(490/1000) = 24/49 *[note: printed ½ + ½ in one cell; this row the substitution in the formula]* **[0.5]**
    - (b) P(E_2/A) = P(E_2)P(A|E_2)/P(A) = ((4/10) x (60/100))/(490/1000) = 24/49 *[note: printed ½ + ½ in one cell; this row the value]* **[0.5]**
- **Board 2022 (Term 2) · 65/5/1 · Q11 [4]: Three persons A, B and C apply for a job of manager in a private company. Chances of their selection are in the ratio 1 : 2 : 4. The probability that A, B and C can introduce changes to increase the profits of a company are (sic) 0.8, 0.5 and 0.3 respectively. If increase in the profit does not take place, find the probability that it is due to the appointment of A.**
    - E_1: A is selected; E_2: B is selected; E_3: C is selected (one bracket for the three lines); F: increase in profit does not take place *[note: printed below the bracket, no mark of its own]* **[0.5]**
    - P(E_1) = 1/7, P(E_2) = 2/7, P(E_3) = 4/7 **[1]**
    - P(F|E_1) = 0.2, P(F|E_2) = 0.5, P(F|E_3) = 0.7 **[1]**
    - P(E_1|F) = P(E_1) P(F|E_1)/(P(E_1) P(F|E_1) + P(E_2) P(F|E_2) + P(E_3) P(F|E_3)) = (1/7 x 2/10)/(1/7 x 2/10 + 2/7 x 5/10 + 4/7 x 7/10) *[note: the 1 is printed beside the substitution; the formula carries no mark of its own]* **[1]**
    - = 2/40 = 1/20 **[0.5]**
- **Board 2022 (Term 2) · 65/5/2 · Q13 [4]: In a factory, machine A produces 30% of total output, machine B produces 25% and the machine C produces the remaining output. The defective items produced by machines A, B and C are 1%, 1.2%, 2% respectively. An item is picked at random from a day's output and found to be defective. Find the probability that it was produced by machine B? (sic)**
    - E_1: Item was produced by A; E_2: Item was produced by B; E_3: Item was produce *[note: sic; produced]* by C; F: Item was defective (one bracket for the four lines) **[0.5]**
    - P(E_1) = 30/100, P(E_2) = 25/100, P(E_3) = 45/100 **[1]**
    - P(F|E_1) = 1/100, P(F|E_2) = 1.2/100, P(F|E_3) = 2/100 *[note: 1.2 printed with a raised dot]* **[1]**
    - P(E_2|F) = P(E_2) P(F|E_2)/(P(E_1) P(F|E_1) + P(E_2) P(F|E_2) + P(E_3) P(F|E_3)) = (25/100 x 1.2/100)/(30/100 x 1/100 + 25/100 x 1.2/100 + 45/100 x 2/100) *[note: the 1 is printed beside the substitution; the formula carries no mark of its own]* **[1]**
    - = 3/(3 + 3 + 9) = 1/5 **[0.5]**
- **Board 2022 (Term 2) · 65/5/3 · Q13 [4]: There are two boxes, namely box-I and box-II. Box-I contains 3 red and 6 black balls. Box-II contains 5 red and 5 black balls. One of the two boxes, (sic) is selected at random and a ball is drawn at random. The ball drawn is found to be red. Find the probability that this red ball comes out from box-II.**
    - E_1: Box I is selected; E_2: Box II is selected; A: A red ball is drawn from the selected bag *[note: sic; box]* (one bracket for the three lines) **[0.5]**
    - P(E_1) = P(E_2) = 1/2 **[1]**
    - P(A|E_1) = 3/9 = 1/3, P(A|E_2) = 5/10 = 1/2 **[1]**
    - P(E_2|A) = P(E_2) P(A|E_2)/(P(E_1) P(A|E_1) + P(E_2) P(A|E_2)) = (1/2 x 1/2)/(1/2 x 1/3 + 1/2 x 1/2) *[note: the 1 is printed beside the substitution; the formula carries no mark of its own]* **[1]**
    - = (1/2)/(1/3 + 1/2) = 3/5 **[0.5]**
- **Board 2022 (Term 2) · 65/B/5 · Q14(b) [2]: (b) What is the probability that the person actually has the disease, given that his test result is positive ?**
    - *[note: the set-up of 2 printed before (a) serves (b) too and is recorded on -Q14-a, so (b) shows 1 of its printed 2]* (b) P(E_1|A) = P(E_1)P(A|E_1)/(Sigma P(E_i)P(A|E_i)) = ((2/1000) x (980/1000))/(5952/1000000) = 1960/5952 = 245/744 *[note: printed ½ + ½ in one cell; this row the substitution in the formula]* **[0.5]**
    - (b) P(E_1|A) = P(E_1)P(A|E_1)/(Sigma P(E_i)P(A|E_i)) = ((2/1000) x (980/1000))/(5952/1000000) = 1960/5952 = 245/744 *[note: printed ½ + ½ in one cell; this row the value]* **[0.5]**
- **Compartment 2022 · 65/B/6 · Q14(b) (VI paper) [2]: (b) If it is given that the selected student has IQ more than 150, find the probability that the student is a girl.**
    - P(E_2|A) = (P(E_2) P(A|E_2))/P(A) = ((40/100) x (10/100))/(7/100) = 4/7 **[2]**

## 20. Bayes' theorem with a guess, a lie or a lost card (§13.5.2)

- **Compartment 2026 · 65/B/7 · Q35A (VI paper) [5]: (a) A card from a pack of 52 cards is lost. From the remaining cards of the pack, two cards are drawn randomly and are found to be both Spades. Find the probability of the lost card being a Spade.**
    - (a) Let the events be E_1: Lost card is of Spade, E_2: Lost card is not of Spade, A: Two drawn cards are of Spade **[1]**
    - P(E_1) = 1/4, P(E_2) = 3/4, **[1]**
    - P(A|E_1) = (12/51) x (11/50), , *[note: sic]* P(A|E_2) = (13/51) x (12/50) **[1]**
    - Probability that lost card is of spade is = P(E_1|A) = P(E_1)P(A|E_1)/(P(E_1)P(A|E_1) + P(E_2)P(A|E_2)) **[0.5]**
    - = ((1/4) x (12/51) x (11/50))/((1/4) x (12/51) x (11/50) + (3/4) x (13/51) x (12/50)) = 132/600 = 11/50 *[note: printed 1 + ½ in one cell; this row the substitution]* **[1]**
    - = ((1/4) x (12/51) x (11/50))/((1/4) x (12/51) x (11/50) + (3/4) x (13/51) x (12/50)) = 132/600 = 11/50 *[note: printed 1 + ½ in one cell; this row 132/600 = 11/50]* **[0.5]**
- **Board 2023 · 65/5/1 · Q35A [5]: (a) In answering a question on a multiple choice test, a student either knows the answer or guesses. Let 3/5 be the probability that he knows the answer and 2/5 be the probability that he guesses. Assuming that a student who guesses at the answer will be correct with probability 1/3. What is the probability that the student knows the answer, given that he answered it correctly ?** (also in 2 other sets)
    - Let events A, B and E be defined as: A : Student knows the answer; B : Student guesses the answer; E : student answered correctly *[note: one brace over the four lines]* **[1]**
    - P(A) = 3/5, P(B) = 2/5 **[0.5]**
    - Here, P(E/A) = 1 and P(E/B) = 1/3 **[1]**
    - By Bayes' Theorem P(A/E) = P(A) . P(E/A)/(P(A) . P(E/A) + P(B) . P(E/B)) = (3/5 x 1)/((3/5 x 1) + (2/5 x 1/3)) *[note: begins on p19; the mark is printed on p20]* **[1.5]**
    - = 9/11 **[1]**
- **Board 2023 · 65/B · Q31A (VI paper) [3]: (a) A man is known to speak the truth 3 out of 5 times. He throws a pair of different coins and reports that he got a pair of heads. Find the probability that a pair of heads actually occurs.**
    - E_1: getting both heads; E_2: Not getting both heads; A: Reporting two heads *[note: 0.5 printed beside a brace over these three lines]* **[0.5]**
    - here, P(E_1) = 1/4, P(E_2) = 3/4; P(A|E_1) = 3/5, P(A|E_2) = 2/5 *[note: the first equation of this line is printed with no mark of its own]* **[1]**
    - P(E_1|A) = (P(E_1).P(A|E_1))/(P(E_1).P(A|E_1) + P(E_2).P(A|E_2)) = ((1/4) x (3/5))/((1/4) x (3/5) + (3/4) x (2/5)) *[note: the first equation of this line is printed with no mark of its own]* **[1]**
    - = 3/9 or 1/3 **[0.5]**
- **Board 2022 (Term 2) · 65/1/1 · Q12 [4]: A card from a pack of 52 playing cards is lost. From the remaining cards, 2 cards are drawn at random without replacement, and are found to be both aces. Find the probability that lost card being (sic) an ace.** (also in 1 other set)
    - E_1: Lost card is an ace; E_2: Lost card is not an ace; A: 2 ace cards are drawn (one bracket for the three lines) **[0.5]**
    - P(E_1) = 1/13, P(E_2) = 12/13 **[1]**
    - P(A/E_1) = 3C2/51C2, P(A/E_2) = 4C2/51C2 **[1]**
    - P(E_1/A) = P(E_1) P(A/E_1)/(P(E_1) P(A/E_1) + P(E_2) P(A/E_2)) = ((1/13)(3C2/51C2))/((1/13).(3C2/51C2) + (12/13).(4C2/51C2)) *[note: printed 1 + ½ in one cell; this row the substitution in the formula]* **[1]**
    - = 3/75 or 1/25 *[note: printed 1 + ½ in one cell; this row the value]* **[0.5]**
- **Board 2022 (Term 2) · 65/1/2 · Q12 [4]: A man is known to speak truth 7 out of 10 times. He threw a pair of dice and reports that doublet appeared. Find the probability that it was actually a doublet.**
    - E_1: doublet appeared; E_2: doublet did not appear; A: He reports doublet (one bracket for the three lines) **[0.5]**
    - P(E_1) = 1/6, P(E_2) = 5/6 **[1]**
    - P(A/E_1) = 7/10, P(A/E_2) = 3/10 **[1]**
    - P(E_1/A) = P(E_1) P(A/E_1)/(P(E_1) P(A/E_1) + P(E_2) P(A/E_2)) = ((1/6).(7/10))/((1/6).(7/10) + (5/6).(3/10)) *[note: the formula line is printed with no mark of its own; the 1 is beside the substitution]* **[1]**
    - = 7/22 **[0.5]**

## Reserved for mocks: don't use

- 2024-6511-Q11, 2024-6511-Q31, 2024-6511-Q37-i, 2024-6511-Q37-ii
- 2024-6512-Q05, 2024-6512-Q29, 2024-6512-Q36-i, 2024-6512-Q36-ii
- 2024-6513-Q17, 2024-6513-Q27, 2024-6513-Q38-i, 2024-6513-Q38-ii
- 2024-6521-Q11, 2024-6521-Q30, 2024-6521-Q38-i, 2024-6521-Q38-ii, 2024-6521-Q38A-iii, 2024-6521-Q38B-iii
- 2024-6522-Q05, 2024-6522-Q28, 2024-6522-Q37-i, 2024-6522-Q37-ii, 2024-6522-Q37A-iii, 2024-6522-Q37B-iii
- 2024-6523-Q17, 2024-6523-Q26, 2024-6523-Q36-i, 2024-6523-Q36-ii, 2024-6523-Q36A-iii, 2024-6523-Q36B-iii
- 2024-6531-Q11, 2024-6531-Q31, 2024-6531-Q36-i, 2024-6531-Q36-ii, 2024-6531-Q36A-iii, 2024-6531-Q36B-iii
- 2024-6532-Q17, 2024-6532-Q29, 2024-6532-Q38-i, 2024-6532-Q38-ii, 2024-6532-Q38A-iii, 2024-6532-Q38B-iii
- 2024-6533-Q17, 2024-6533-Q27, 2024-6533-Q37-i, 2024-6533-Q37-ii, 2024-6533-Q37A-iii, 2024-6533-Q37B-iii
- 2024-6541-Q17, 2024-6541-Q31A, 2024-6541-Q31B, 2024-6541-Q38-i, 2024-6541-Q38-ii, 2024-6541-Q38A-iii, 2024-6541-Q38B-iii
- 2024-6542-Q03, 2024-6542-Q29A, 2024-6542-Q29B, 2024-6542-Q37-i, 2024-6542-Q37-ii, 2024-6542-Q37A-iii, 2024-6542-Q37B-iii
- 2024-6543-Q12, 2024-6543-Q29A, 2024-6543-Q29B, 2024-6543-Q36-i, 2024-6543-Q36-ii, 2024-6543-Q36A-iii, 2024-6543-Q36B-iii
- 2025-6511-Q07, 2025-6511-Q30A-i, 2025-6511-Q30A-ii, 2025-6511-Q30B, 2025-6511-Q38-i, 2025-6511-Q38-ii
- 2025-6512-Q01, 2025-6512-Q29A-i, 2025-6512-Q29A-ii, 2025-6512-Q29B, 2025-6512-Q36-i, 2025-6512-Q36-ii
- 2025-6513-Q07, 2025-6513-Q31A-i, 2025-6513-Q31A-ii, 2025-6513-Q31B, 2025-6513-Q37-i, 2025-6513-Q37-ii
- 2025-6521-Q07, 2025-6521-Q30A, 2025-6521-Q30B, 2025-6521-Q37-ii, 2025-6521-Q37-iii, 2025-6521-Q37A-i, 2025-6521-Q37B-i
- 2025-6522-Q11, 2025-6522-Q13, 2025-6522-Q30A, 2025-6522-Q30B, 2025-6522-Q36-ii, 2025-6522-Q36-iii, 2025-6522-Q36A-i, 2025-6522-Q36B-i
- 2025-6523-Q10, 2025-6523-Q11, 2025-6523-Q29A, 2025-6523-Q29B, 2025-6523-Q37-ii, 2025-6523-Q37-iii, 2025-6523-Q37A-i, 2025-6523-Q37B-i
- 2025-6541-Q19, 2025-6541-Q29A, 2025-6541-Q29B, 2025-6541-Q36-i, 2025-6541-Q36-ii, 2025-6541-Q36A-iii, 2025-6541-Q36B-iii
- 2025-6542-Q19, 2025-6542-Q26A, 2025-6542-Q26B, 2025-6542-Q29A, 2025-6542-Q29B-i, 2025-6542-Q29B-ii, 2025-6542-Q36-i, 2025-6542-Q36-ii, 2025-6542-Q36A-iii, 2025-6542-Q36B-iii
- 2025-6543-Q19, 2025-6543-Q29A-i, 2025-6543-Q29A-ii, 2025-6543-Q29A-iii, 2025-6543-Q29B-i, 2025-6543-Q29B-ii, 2025-6543-Q29B-iii, 2025-6543-Q36-i, 2025-6543-Q36-ii, 2025-6543-Q36A-iii, 2025-6543-Q36B-iii
- 2025-6551-Q02, 2025-6551-Q31A-i, 2025-6551-Q31A-ii, 2025-6551-Q31B-i, 2025-6551-Q31B-ii, 2025-6551-Q38-i, 2025-6551-Q38-ii
- 2025-6552-Q07, 2025-6552-Q27A-i, 2025-6552-Q27A-ii, 2025-6552-Q27B-i, 2025-6552-Q27B-ii, 2025-6552-Q36-i, 2025-6552-Q36-ii
- 2025-6553-Q06, 2025-6553-Q29A-i, 2025-6553-Q29A-ii, 2025-6553-Q29B-i, 2025-6553-Q29B-ii, 2025-6553-Q37-i, 2025-6553-Q37-ii
- 2025-6561-Q18, 2025-6561-Q31-i, 2025-6561-Q31-ii, 2025-6561-Q38-i, 2025-6561-Q38-ii
- 2025-6562-Q18, 2025-6562-Q31, 2025-6562-Q36-i, 2025-6562-Q36-ii
- 2025-6563-Q18, 2025-6563-Q31, 2025-6563-Q37-i, 2025-6563-Q37-ii
- 2025-6571-Q17, 2025-6571-Q18, 2025-6571-Q25A, 2025-6571-Q25B, 2025-6571-Q38-i, 2025-6571-Q38-ii
- 2025-6572-Q15, 2025-6572-Q17, 2025-6572-Q21A, 2025-6572-Q21B, 2025-6572-Q36-i, 2025-6572-Q36-ii
- 2025-6573-Q16, 2025-6573-Q17, 2025-6573-Q23A, 2025-6573-Q23B, 2025-6573-Q37-i, 2025-6573-Q37-ii
