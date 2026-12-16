<p align="center"><img src="https://algorithmxlr8.io/logo-mark.png" width="56" alt="AlgorithmXlr8.io logo" /></p>
<h3 align="center">AlgorithmXlr8.io</h3>
<p align="center"><sub>Solved and synced automatically from <a href="https://algorithmxlr8.io">AlgorithmXlr8.io</a></sub></p>

---

# Backspace String Compare

**Difficulty:** `Easy`

## Problem

Given two strings s and t, return true if they are equal when both are typed into empty text editors. '#' means a backspace character.

Note that after backspacing an empty text, the text will continue empty.

Typing a string means reading it from left to right: a letter is appended to the end of the current text, and a '#' deletes the last character of the current text if there is one. The two texts are compared only after every character, including every backspace, has been processed. Both texts may end up empty, and two empty texts are equal.

Follow up: can you solve it in O(n) time and O(1) space?

Input format: the first line contains the string s and the second line contains the string t.

Output format: print true if the two typed texts are equal, otherwise print false.

## Examples

### Example 1

**Input**
```
s = "ab#c", t = "ad#c"
```
**Output**
```
true
```

**Explanation:** Both s and t become "ac".

### Example 2

**Input**
```
s = "ab##", t = "c#d#"
```
**Output**
```
true
```

**Explanation:** Both s and t become "".

### Example 3

**Input**
```
s = "a#c", t = "b"
```
**Output**
```
false
```

**Explanation:** s becomes "c" while t becomes "b".

---

Solved on [AlgorithmXlr8.io](https://algorithmxlr8.io/solve-dsa/backspace-string-compare).