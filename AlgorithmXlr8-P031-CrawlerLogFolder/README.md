<p align="center"><img src="https://algorithmxlr8.io/logo-mark.png" width="56" alt="AlgorithmXlr8.io logo" /></p>
<h3 align="center">AlgorithmXlr8.io</h3>
<p align="center"><sub>Solved and synced automatically from <a href="https://algorithmxlr8.io">AlgorithmXlr8.io</a></sub></p>

---

# Crawler Log Folder

**Difficulty:** `Easy`

## Problem

A file system keeps a log each time some user performs a change folder operation.

The operations are described below:
- "../" : Move to the parent folder of the current folder. (If you are already in the main folder, remain in the same folder).
- "./" : Remain in the same folder.
- "x/" : Move to the child folder named x (This folder is guaranteed to always exist).

You are given a list of strings logs where logs[i] is the operation performed by the user at the ith step.

The file system starts in the main folder, then the operations in logs are performed.

Return the minimum number of operations needed to go back to the main folder after the change folder operations.

Every "x/" goes one level deeper and every "../" goes one level up (never above the main folder), so the answer is the depth of the final folder below the main folder.

Input format: the first line contains n, the number of log entries. Each of the next n lines contains one log entry exactly as written, for example d1/, ../ or ./.

Output format: print a single integer, the minimum number of "../" operations needed to return to the main folder.

## Examples

### Example 1

**Input**
```
logs = ["d1/","d2/","../","d21/","./"]
```
**Output**
```
2
```

**Explanation:** The depth goes 1 (d1), 2 (d2), 1 (back to d1), 2 (d21), 2 (stay). Use this change folder operation "../" 2 times and go back to the main folder.

### Example 2

**Input**
```
logs = ["d1/","../","../","../"]
```
**Output**
```
0
```

**Explanation:** After d1/ and the first ../ we are back in the main folder. The next two ../ operations keep us in the main folder, so no operation is needed.

---

Solved on [AlgorithmXlr8.io](https://algorithmxlr8.io/solve-dsa/crawler-log-folder).