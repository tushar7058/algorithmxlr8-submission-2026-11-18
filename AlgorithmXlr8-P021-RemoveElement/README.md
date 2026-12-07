<p align="center"><img src="https://algorithmxlr8.io/logo-mark.png" width="56" alt="AlgorithmXlr8.io logo" /></p>
<h3 align="center">AlgorithmXlr8.io</h3>
<p align="center"><sub>Solved and synced automatically from <a href="https://algorithmxlr8.io">AlgorithmXlr8.io</a></sub></p>

---

# Remove Element

**Difficulty:** `Easy`

## Problem

Given an integer array nums and an integer val, remove all occurrences of val in nums in-place. Then return the number of elements in nums which are not equal to val.

Consider the number of elements in nums which are not equal to val to be k. To get accepted, you need to do the following things:
- Change the array nums such that the first k elements of nums contain the elements which are not equal to val.
- The remaining elements of nums after position k are not important, and neither is the size of nums.
- Return k.

On LeetCode the first k elements may be in any order. Here they are printed and compared exactly, so the k kept elements must stay in their original relative order. The usual two pointer copy (walk through nums and copy every element that is not val to the next free position) gives exactly this order.

If nums is empty or every element equals val, k is 0.

Input format: the first line contains two integers n and val, where n is the length of nums. The second line contains the n integers of nums separated by spaces.

Output format: print k on the first line. On the second line print the k remaining elements in their original order, separated by single spaces.

## Examples

### Example 1

**Input**
```
nums = [3,2,2,3], val = 3
```
**Output**
```
2
2 2
```

**Explanation:** Both 3's are removed. The two 2's remain, so k = 2 and the first two elements are 2 and 2.

### Example 2

**Input**
```
nums = [0,1,2,2,3,0,4,2], val = 2
```
**Output**
```
5
0 1 3 0 4
```

**Explanation:** The three 2's are removed. The other five elements keep their order: 0, 1, 3, 0, 4, so k = 5.

---

Solved on [AlgorithmXlr8.io](https://algorithmxlr8.io/solve-dsa/remove-element).