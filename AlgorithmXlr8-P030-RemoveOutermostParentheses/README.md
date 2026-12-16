<p align="center"><img src="https://algorithmxlr8.io/logo-mark.png" width="56" alt="AlgorithmXlr8.io logo" /></p>
<h3 align="center">AlgorithmXlr8.io</h3>
<p align="center"><sub>Solved and synced automatically from <a href="https://algorithmxlr8.io">AlgorithmXlr8.io</a></sub></p>

---

# Remove Outermost Parentheses

**Difficulty:** `Easy`

## Problem

A valid parentheses string is either empty "", "(" + A + ")", or A + B, where A and B are valid parentheses strings, and + represents string concatenation. For example, "", "()", "(())()", and "(()(()))" are all valid parentheses strings.

A valid parentheses string s is primitive if it is nonempty, and there does not exist a way to split it into s = A + B, with A and B nonempty valid parentheses strings.

Given a valid parentheses string s, consider its primitive decomposition: s = P1 + P2 + ... + Pk, where each Pi is a primitive valid parentheses string. Return s after removing the outermost parentheses of every primitive string in the primitive decomposition of s.

The decomposition is found by keeping a depth counter: a primitive piece starts when the depth goes from 0 to 1 and ends when it returns to 0. Its first and last characters are the outermost pair, and everything between them is kept. A piece "()" contributes nothing, so the whole result can be empty.

Input format: a single line containing s.

Output format: print the resulting string. If the result is the empty string, print (empty) instead.

## Examples

### Example 1

**Input**
```
s = "(()())(())"
```
**Output**
```
()()()
```

**Explanation:** The primitive decomposition is "(()())" + "(())". Removing the outer parentheses of each piece gives "()()" + "()" = "()()()".

### Example 2

**Input**
```
s = "()()"
```
**Output**
```
(empty)
```

**Explanation:** The primitive decomposition is "()" + "()". Removing the outer parentheses of each piece gives "" + "" = "", so the output is (empty).

---

Solved on [AlgorithmXlr8.io](https://algorithmxlr8.io/solve-dsa/remove-outermost-parentheses).