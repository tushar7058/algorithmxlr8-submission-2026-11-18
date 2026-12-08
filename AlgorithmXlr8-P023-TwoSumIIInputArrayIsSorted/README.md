<p align="center"><img src="https://algorithmxlr8.io/logo-mark.png" width="56" alt="AlgorithmXlr8.io logo" /></p>
<h3 align="center">AlgorithmXlr8.io</h3>
<p align="center"><sub>Solved and synced automatically from <a href="https://algorithmxlr8.io">AlgorithmXlr8.io</a></sub></p>

---

# Two Sum II - Input Array Is Sorted

**Difficulty:** `Medium`

## Problem

Given a 1-indexed array of integers numbers that is already sorted in non-decreasing order, find two numbers such that they add up to a specific target number. Let these two numbers be numbers[index1] and numbers[index2] where 1 <= index1 < index2 <= numbers.length.

Return the indices of the two numbers, index1 and index2, as an integer array [index1, index2] of length 2. The indices are 1-based, so the first element of the array has index 1.

The tests are generated such that there is exactly one solution. You may not use the same element twice, but two different positions may hold equal values.

Your solution must use only constant extra space.

Input format: the first line contains two integers n and target separated by a space. The second line contains the n integers of numbers, already sorted in non-decreasing order, separated by single spaces.

Output format: print index1 and index2 (1-based, index1 < index2) on one line, separated by a single space.

## Examples

### Example 1

**Input**
```
numbers = [2,7,11,15], target = 9
```
**Output**
```
[1,2]
```

**Explanation:** The sum of 2 and 7 is 9. Therefore, index1 = 1, index2 = 2. We return [1, 2].

### Example 2

**Input**
```
numbers = [2,3,4], target = 6
```
**Output**
```
[1,3]
```

**Explanation:** The sum of 2 and 4 is 6. Therefore index1 = 1, index2 = 3. We return [1, 3].

### Example 3

**Input**
```
numbers = [-1,0], target = -1
```
**Output**
```
[1,2]
```

**Explanation:** The sum of -1 and 0 is -1. Therefore index1 = 1, index2 = 2. We return [1, 2].

---

Solved on [AlgorithmXlr8.io](https://algorithmxlr8.io/solve-dsa/two-sum-ii-input-array-is-sorted).