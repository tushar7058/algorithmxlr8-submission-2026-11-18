<p align="center"><img src="https://algorithmxlr8.io/logo-mark.png" width="56" alt="AlgorithmXlr8.io logo" /></p>
<h3 align="center">AlgorithmXlr8.io</h3>
<p align="center"><sub>Solved and synced automatically from <a href="https://algorithmxlr8.io">AlgorithmXlr8.io</a></sub></p>

---

# Reverse Vowels of a String

**Difficulty:** `Easy`

## Problem

Given a string s, reverse only all the vowels in the string and return it.

The vowels are 'a', 'e', 'i', 'o', and 'u', and they can appear in both lower and upper cases, more than once.

Every character that is not a vowel (consonants, digits, spaces, punctuation) stays at exactly the same index. The vowels keep their own case but their order is reversed: the first vowel in s swaps places with the last vowel, the second with the second to last, and so on. The letter 'y' is not a vowel. A string with zero or one vowel is returned unchanged.

Two pointers work well: move one from the left and one from the right, each skipping non vowels, and swap when both point at vowels.

Input format: a single line containing s.

Output format: print the string after reversing its vowels.

## Examples

### Example 1

**Input**
```
s = "hello"
```
**Output**
```
holle
```

**Explanation:** The vowels are e (index 1) and o (index 4). Swapping them gives "holle".

### Example 2

**Input**
```
s = "leetcode"
```
**Output**
```
leotcede
```

**Explanation:** The vowels in order are e, e, o, e. Reversed they are e, o, e, e, and putting them back into the vowel positions gives "leotcede".

### Example 3

**Input**
```
s = "DesignGurus"
```
**Output**
```
DusugnGires
```

**Explanation:** The vowels in order are e, i, u, u. Reversed they are u, u, i, e. The consonants D, s, g, n, G, r, s stay where they are, giving "DusugnGires".

---

Solved on [AlgorithmXlr8.io](https://algorithmxlr8.io/solve-dsa/reverse-vowels-of-a-string).