<p align="center"><img src="https://algorithmxlr8.io/logo-mark.png" width="56" alt="AlgorithmXlr8.io logo" /></p>
<h3 align="center">AlgorithmXlr8.io</h3>
<p align="center"><sub>Solved and synced automatically from <a href="https://algorithmxlr8.io">AlgorithmXlr8.io</a></sub></p>

---

# Container With Most Water

**Difficulty:** `Medium`

## Problem

You are given an integer array height of length n. There are n vertical lines drawn such that the two endpoints of the i-th line are (i, 0) and (i, height[i]).

Find two lines that together with the x-axis form a container, such that the container contains the most water.

Return the maximum amount of water a container can store.

Notice that you may not slant the container. The amount of water between lines i and j (i < j) is (j - i) * min(height[i], height[j]), because the water level can not rise above the shorter of the two lines. The lines in between do not block the water.

Input format: the first line contains n. The second line contains the n heights separated by spaces.

Output format: print a single integer, the maximum amount of water.

## Examples

### Example 1

**Input**
```
height = [1,8,6,2,5,4,8,3,7]
```
**Output**
```
49
```

**Explanation:** The best pair is the line at index 1 (height 8) and the line at index 8 (height 7). The width is 8 - 1 = 7 and the water level is min(8, 7) = 7, so the area is 7 * 7 = 49.

### Example 2

**Input**
```
height = [1,1]
```
**Output**
```
1
```

**Explanation:** There is only one pair of lines. The width is 1 and the height is 1, so the area is 1.

---

Solved on [AlgorithmXlr8.io](https://algorithmxlr8.io/solve-dsa/container-with-most-water).