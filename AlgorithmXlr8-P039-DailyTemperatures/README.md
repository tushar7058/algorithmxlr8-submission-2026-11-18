<p align="center"><img src="https://algorithmxlr8.io/logo-mark.png" width="56" alt="AlgorithmXlr8.io logo" /></p>
<h3 align="center">AlgorithmXlr8.io</h3>
<p align="center"><sub>Solved and synced automatically from <a href="https://algorithmxlr8.io">AlgorithmXlr8.io</a></sub></p>

---

# Daily Temperatures

**Difficulty:** `Medium`

## Problem

Given an array of integers temperatures that represents the daily temperatures, return an array answer such that answer[i] is the number of days you have to wait after the ith day to get a warmer temperature. If there is no future day for which this is possible, keep answer[i] == 0 instead.

A warmer temperature means strictly higher: a later day with the same temperature does not count. If the first warmer day after day i is day j, then answer[i] = j - i. The last day always has answer 0.

Input format: the first line contains n, the number of days. The second line contains the n temperatures separated by spaces.

Output format: print the n values of answer on one line, separated by single spaces.

## Examples

### Example 1

**Input**
```
temperatures = [73,74,75,71,69,72,76,73]
```
**Output**
```
[1,1,4,2,1,1,0,0]
```

**Explanation:** Day 0 (73) is followed by 74 on day 1, so 1. Day 1 (74) is followed by 75 on day 2, so 1. Day 2 (75) waits until 76 on day 6, so 4. Day 3 (71) waits until 72 on day 5, so 2. Day 4 (69) waits until day 5, so 1. Day 5 (72) waits until day 6, so 1. Days 6 (76) and 7 (73) never see a warmer day, so 0.

### Example 2

**Input**
```
temperatures = [30,40,50,60]
```
**Output**
```
[1,1,1,0]
```

**Explanation:** The temperature rises every day, so each day waits exactly one day, except the last day which has no future day.

---

Solved on [AlgorithmXlr8.io](https://algorithmxlr8.io/solve-dsa/daily-temperatures).