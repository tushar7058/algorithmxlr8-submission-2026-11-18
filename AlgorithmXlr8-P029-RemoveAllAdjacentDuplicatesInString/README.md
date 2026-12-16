<p align="center"><img src="https://algorithmxlr8.io/logo-mark.png" width="56" alt="AlgorithmXlr8.io logo" /></p>
<h3 align="center">AlgorithmXlr8.io</h3>
<p align="center"><sub>Solved and synced automatically from <a href="https://algorithmxlr8.io">AlgorithmXlr8.io</a></sub></p>

---

# Remove All Adjacent Duplicates In String

**Difficulty:** `Easy`

## Problem

You are given a string s consisting of lowercase English letters. A duplicate removal consists of choosing two adjacent and equal letters and removing them.

We repeatedly make duplicate removals on s until we no longer can.

Return the final string after all such duplicate removals have been made. It can be proven that the answer is unique.

A removal can create a new adjacent pair: in "abba", removing "bb" leaves "aa", which is then removed as well. The order in which pairs are removed does not change the final string, and a stack that pushes each letter and pops when the top equals the next letter produces it in one pass.

Note: unlike LeetCode, where an empty result is returned as the empty string "", this problem asks you to print (empty) when every letter has been removed, so that the output is never a blank line.

Input format: a single line containing the string s.

Output format: print the final string after all removals. If the final string is empty, print (empty) instead.

## Examples

### Example 1

**Input**
```
s = "abbaca"
```
**Output**
```
"ca"
```

**Explanation:** In "abbaca" we could remove "bb" since the letters are adjacent and equal, and this is the only possible move. The result of this move is that the string is "aaca", of which only "aa" is possible, so the final string is "ca".

### Example 2

**Input**
```
s = "azxxzy"
```
**Output**
```
"ay"
```

**Explanation:** Removing "xx" gives "azzy". Now "zz" is adjacent and equal, and removing it gives "ay", which has no adjacent equal letters.

---

Solved on [AlgorithmXlr8.io](https://algorithmxlr8.io/solve-dsa/remove-all-adjacent-duplicates-in-string).