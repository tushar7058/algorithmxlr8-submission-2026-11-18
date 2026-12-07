<p align="center"><img src="https://algorithmxlr8.io/logo-mark.png" width="56" alt="AlgorithmXlr8.io logo" /></p>
<h3 align="center">AlgorithmXlr8.io</h3>
<p align="center"><sub>Solved and synced automatically from <a href="https://algorithmxlr8.io">AlgorithmXlr8.io</a></sub></p>

---

# First Unique Character in a String

**Difficulty:** `Easy`

## Problem

Given a string s, find the first non-repeating character in it and return its index. If it does not exist, return -1.

A character is non-repeating when it occurs exactly once in the whole string, not only among its neighbours. The first one is the non-repeating character with the smallest index. Indices are 0-based.

A simple way is to count every letter in one pass and then scan the string again to find the first position whose letter has a count of 1.

Input format: a single line containing the string s (lowercase English letters only).

Output format: print a single integer, the index of the first non-repeating character, or -1 if every character repeats.

## Examples

### Example 1

**Input**
```
s = "leetcode"
```
**Output**
```
0
```

**Explanation:** The character 'l' at index 0 is the first character that does not occur at any other index.

### Example 2

**Input**
```
s = "loveleetcode"
```
**Output**
```
2
```

**Explanation:** 'l' and 'o' both appear more than once. 'v' at index 2 appears only once, so the answer is 2.

### Example 3

**Input**
```
s = "aabb"
```
**Output**
```
-1
```

**Explanation:** Every character appears twice, so there is no non-repeating character.

---

Solved on [AlgorithmXlr8.io](https://algorithmxlr8.io/solve-dsa/first-unique-character-in-a-string).