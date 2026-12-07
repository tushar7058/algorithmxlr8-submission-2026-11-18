<p align="center"><img src="https://algorithmxlr8.io/logo-mark.png" width="56" alt="AlgorithmXlr8.io logo" /></p>
<h3 align="center">AlgorithmXlr8.io</h3>
<p align="center"><sub>Solved and synced automatically from <a href="https://algorithmxlr8.io">AlgorithmXlr8.io</a></sub></p>

---

# Ransom Note

**Difficulty:** `Easy`

## Problem

Given two strings ransomNote and magazine, return true if ransomNote can be constructed by using the letters from magazine and false otherwise.

Each letter in magazine can only be used once in ransomNote.

In other words, for every letter c, the number of times c appears in ransomNote must be at most the number of times c appears in magazine. The order of the letters does not matter, and magazine may contain extra letters that are never used. Since both strings contain only lowercase English letters, counting each letter with an array of 26 counters is enough.

Input format: the first line contains the string ransomNote and the second line contains the string magazine.

Output format: print true if ransomNote can be constructed from magazine, otherwise print false (lowercase).

## Examples

### Example 1

**Input**
```
ransomNote = "a", magazine = "b"
```
**Output**
```
false
```

**Explanation:** ransomNote needs one "a", but magazine has no "a".

### Example 2

**Input**
```
ransomNote = "aa", magazine = "ab"
```
**Output**
```
false
```

**Explanation:** ransomNote needs two "a" letters, but magazine has only one, and each letter can be used once.

### Example 3

**Input**
```
ransomNote = "aa", magazine = "aab"
```
**Output**
```
true
```

**Explanation:** magazine has two "a" letters, which is enough. The "b" is simply not used.

---

Solved on [AlgorithmXlr8.io](https://algorithmxlr8.io/solve-dsa/ransom-note).