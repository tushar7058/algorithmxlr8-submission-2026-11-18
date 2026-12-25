<p align="center"><img src="https://algorithmxlr8.io/logo-mark.png" width="56" alt="AlgorithmXlr8.io logo" /></p>
<h3 align="center">AlgorithmXlr8.io</h3>
<p align="center"><sub>Solved and synced automatically from <a href="https://algorithmxlr8.io">AlgorithmXlr8.io</a></sub></p>

---

# Remove K Digits

**Difficulty:** `Medium`

## Problem

Given a string num representing a non-negative integer, and an integer k, return the smallest possible integer after removing exactly k digits from num.

The remaining digits keep their original relative order; you only choose which k digits to delete. The result is read as a number, so leading zeros are not written: after removal, strip any zeros at the front. If no digits remain, or only zeros remain, the answer is "0".

A greedy idea works well: scanning from left to right, whenever the current digit is smaller than the last kept digit and deletions are still available, deleting that larger kept digit makes the number smaller. Any deletions left over at the end are taken from the right end.

Input format: a single line containing the string num and the integer k, separated by a space.

Output format: print the smallest possible number as a string without leading zeros (print 0 if the result is zero or empty).

## Examples

### Example 1

**Input**
```
num = "1432219", k = 3
```
**Output**
```
1219
```

**Explanation:** Remove the three digits 4, 3 and 2 (the first 2) to form the new number 1219, which is the smallest possible.

### Example 2

**Input**
```
num = "10200", k = 1
```
**Output**
```
200
```

**Explanation:** Remove the leading 1 and the number becomes 0200. Leading zeros are dropped, so the answer is 200.

### Example 3

**Input**
```
num = "10", k = 2
```
**Output**
```
0
```

**Explanation:** Both digits are removed and nothing is left, which counts as 0.

---

Solved on [AlgorithmXlr8.io](https://algorithmxlr8.io/solve-dsa/remove-k-digits).