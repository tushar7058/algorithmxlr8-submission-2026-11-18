<p align="center"><img src="https://algorithmxlr8.io/logo-mark.png" width="56" alt="AlgorithmXlr8.io logo" /></p>
<h3 align="center">AlgorithmXlr8.io</h3>
<p align="center"><sub>Solved and synced automatically from <a href="https://algorithmxlr8.io">AlgorithmXlr8.io</a></sub></p>

---

# Valid Anagram

**Difficulty:** `Easy`

## Problem

Given two strings s and t, return true if t is an anagram of s, and false otherwise.

An anagram is a word or phrase formed by rearranging the letters of a different word or phrase, using all the original letters exactly once. In other words, t is an anagram of s exactly when both strings contain every letter the same number of times. Two strings of different lengths can never be anagrams of each other.

Input format: the first line contains the string s. The second line contains the string t.

Output format: print true if t is an anagram of s, otherwise print false.

Follow up: What if the inputs contain Unicode characters? How would you adapt your solution to such a case?

## Examples

### Example 1

**Input**
```
s = "anagram", t = "nagaram"
```
**Output**
```
true
```

**Explanation:** Both strings contain the letter a three times and the letters n, g, r and m once each.

### Example 2

**Input**
```
s = "rat", t = "car"
```
**Output**
```
false
```

**Explanation:** rat contains a t but no c, while car contains a c but no t.

### Example 3

**Input**
```
s = "ab", t = "a"
```
**Output**
```
false
```

**Explanation:** The strings have different lengths, so t cannot use every letter of s exactly once.

---

Solved on [AlgorithmXlr8.io](https://algorithmxlr8.io/solve-dsa/valid-anagram).