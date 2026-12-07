<p align="center"><img src="https://algorithmxlr8.io/logo-mark.png" width="56" alt="AlgorithmXlr8.io logo" /></p>
<h3 align="center">AlgorithmXlr8.io</h3>
<p align="center"><sub>Solved and synced automatically from <a href="https://algorithmxlr8.io">AlgorithmXlr8.io</a></sub></p>

---

# Squares of a Sorted Array

**Difficulty:** `Easy`

## Problem

Given an integer array nums sorted in non-decreasing order, return an array of the squares of each number sorted in non-decreasing order.

Because nums can contain negative numbers, squaring can change the order: a negative number with a large absolute value becomes a large square. For example, -4 is smaller than 3 but 16 is larger than 9. The result must contain exactly one square for every element of nums, duplicates included, arranged from smallest to largest.

Follow up: squaring each element and sorting the new array is very trivial. Could you find an O(n) solution using a different approach, for example two pointers that start at both ends of nums?

Input format: The first line contains the integer n, the length of nums. The second line contains the n integers of nums in non-decreasing order, separated by spaces.

Output format: Print the n squared values in non-decreasing order on one line, separated by single spaces.

## Examples

### Example 1

**Input**
```
nums = [-4,-1,0,3,10]
```
**Output**
```
[0,1,9,16,100]
```

**Explanation:** After squaring, the array becomes [16,1,0,9,100]. After sorting, it becomes [0,1,9,16,100].

### Example 2

**Input**
```
nums = [-7,-3,2,3,11]
```
**Output**
```
[4,9,9,49,121]
```

**Explanation:** The squares are [49,9,4,9,121]. Sorted, they are [4,9,9,49,121]. Both -3 and 3 give 9, so 9 appears twice.

---

Solved on [AlgorithmXlr8.io](https://algorithmxlr8.io/solve-dsa/squares-of-a-sorted-array).