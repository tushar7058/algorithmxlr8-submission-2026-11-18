<p align="center"><img src="https://algorithmxlr8.io/logo-mark.png" width="56" alt="AlgorithmXlr8.io logo" /></p>
<h3 align="center">AlgorithmXlr8.io</h3>
<p align="center"><sub>Solved and synced automatically from <a href="https://algorithmxlr8.io">AlgorithmXlr8.io</a></sub></p>

---

# Next Greater Node In Linked List

**Difficulty:** `Medium`

## Problem

You are given the head of a linked list with n nodes.

For each node in the list, find the value of the next greater node. That is, for each node, find the value of the first node that is next to it and has a strictly larger value than it.

Return an integer array answer where answer[i] is the value of the next greater node of the ith node (1-indexed). If the ith node does not have a next greater node, set answer[i] = 0.

The search for each node only moves forward towards the tail of the list; it never wraps around. A node with an equal value is not greater. The last node always gets 0.

Input format: The first line contains an integer n, the number of nodes. The second line contains n space-separated integers, the node values from head to tail.

Output format: Print n integers, answer[1] to answer[n], space-separated on a single line.

## Examples

### Example 1

**Input**
```
head = [2,1,5]
```
**Output**
```
[5,5,0]
```

**Explanation:** The first node (2) and the second node (1) both see 5 as the first larger value after them. The last node (5) has nothing after it, so its answer is 0.

### Example 2

**Input**
```
head = [2,7,4,3,5]
```
**Output**
```
[7,0,5,5,0]
```

**Explanation:** 2 -> 7. 7 has no larger value after it, so 0. 4 -> 5 and 3 -> 5. The last node 5 gets 0.

---

Solved on [AlgorithmXlr8.io](https://algorithmxlr8.io/solve-dsa/next-greater-node-in-linked-list).