<p align="center"><img src="https://algorithmxlr8.io/logo-mark.png" width="56" alt="AlgorithmXlr8.io logo" /></p>
<h3 align="center">AlgorithmXlr8.io</h3>
<p align="center"><sub>Solved and synced automatically from <a href="https://algorithmxlr8.io">AlgorithmXlr8.io</a></sub></p>

---

# Is Subsequence

**Difficulty:** `Easy`

## Problem

Given two strings s and t, return true if s is a subsequence of t, or false otherwise.

A subsequence of a string is a new string that is formed from the original string by deleting some (can be none) of the characters without disturbing the relative positions of the remaining characters. (i.e., "ace" is a subsequence of "abcde" while "aec" is not).

Notes:
- The empty string is a subsequence of every string, so the answer is true when s is empty.
- Each character of t can be used for at most one character of s.

Follow-up: suppose there are lots of incoming s, say s1, s2, ..., sk where k >= 10^9, and you want to check one by one to see if t has its subsequence. In this scenario, how would you change your code?

Input format: the first line contains s and the second line contains t. A line is empty when its string is empty.

Output format: print true if s is a subsequence of t, otherwise print false.

## Examples

### Example 1

**Input**
```
s = "abc", t = "ahbgdc"
```
**Output**
```
true
```

**Explanation:** a, b and c appear in t in the same relative order, at positions 0, 2 and 5.

### Example 2

**Input**
```
s = "axc", t = "ahbgdc"
```
**Output**
```
false
```

**Explanation:** t has no 'x', so s cannot be formed from t.

---

Solved on [AlgorithmXlr8.io](https://algorithmxlr8.io/solve-dsa/is-subsequence).