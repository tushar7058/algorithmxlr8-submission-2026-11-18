<p align="center"><img src="https://algorithmxlr8.io/logo-mark.png" width="56" alt="AlgorithmXlr8.io logo" /></p>
<h3 align="center">AlgorithmXlr8.io</h3>
<p align="center"><sub>Solved and synced automatically from <a href="https://algorithmxlr8.io">AlgorithmXlr8.io</a></sub></p>

---

# Baseball Game

**Difficulty:** `Easy`

## Problem

You are keeping the scores for a baseball game with strange rules. At the beginning of the game, you start with an empty record.

You are given a list of strings operations, where operations[i] is the ith operation you must apply to the record and is one of the following:

- An integer x: record a new score of x.
- '+': record a new score that is the sum of the previous two scores.
- 'D': record a new score that is the double of the previous score.
- 'C': invalidate the previous score, removing it from the record.

Return the sum of all the scores on the record after applying all the operations.

The test cases are generated such that the answer and all intermediate calculations fit in a 32-bit integer and that all operations are valid: '+' always has at least two previous scores, and 'C' and 'D' always have at least one. "Previous" always refers to the scores currently on the record, so after a 'C' the score before the removed one becomes the previous score again.

Input format: the first line contains an integer n, the number of operations. Each of the next n lines contains one operation: an integer, +, D or C.

Output format: print a single integer, the sum of the scores left on the record (0 if the record is empty).

## Examples

### Example 1

**Input**
```
ops = ["5","2","C","D","+"]
```
**Output**
```
30
```

**Explanation:** "5" adds 5 to the record, record is now [5]. "2" adds 2, record is now [5, 2]. "C" invalidates and removes the previous score, record is now [5]. "D" adds 2 * 5 = 10, record is now [5, 10]. "+" adds 5 + 10 = 15, record is now [5, 10, 15]. The total sum is 5 + 10 + 15 = 30.

### Example 2

**Input**
```
ops = ["5","-2","4","C","D","9","+","+"]
```
**Output**
```
27
```

**Explanation:** "5" gives [5]. "-2" gives [5, -2]. "4" gives [5, -2, 4]. "C" removes 4, giving [5, -2]. "D" adds 2 * -2 = -4, giving [5, -2, -4]. "9" gives [5, -2, -4, 9]. "+" adds -4 + 9 = 5, giving [5, -2, -4, 9, 5]. "+" adds 9 + 5 = 14, giving [5, -2, -4, 9, 5, 14]. The total sum is 27.

---

Solved on [AlgorithmXlr8.io](https://algorithmxlr8.io/solve-dsa/baseball-game).