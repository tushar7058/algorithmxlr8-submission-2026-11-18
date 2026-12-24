<p align="center"><img src="https://algorithmxlr8.io/logo-mark.png" width="56" alt="AlgorithmXlr8.io logo" /></p>
<h3 align="center">AlgorithmXlr8.io</h3>
<p align="center"><sub>Solved and synced automatically from <a href="https://algorithmxlr8.io">AlgorithmXlr8.io</a></sub></p>

---

# Min Stack

**Difficulty:** `Medium`

## Problem

Design a stack that supports push, pop, top, and retrieving the minimum element in constant time.

Implement the MinStack class:
- MinStack() initializes the stack object.
- void push(int val) pushes the element val onto the stack.
- void pop() removes the element on the top of the stack.
- int top() gets the top element of the stack.
- int getMin() retrieves the minimum element in the stack.

You must implement a solution with O(1) time complexity for each function.

The stack starts empty. After a pop, getMin must report the minimum of the elements that are still in the stack.

Input format: the first line contains q, the number of operations. Each of the next q lines contains one operation: push val, pop, top or getMin.

Output format: for every top and getMin operation, print its return value on its own line, in the order the operations are performed. push and pop print nothing.

## Examples

### Example 1

**Input**
```
operations = ["push -2","push 0","push -3","getMin","pop","top","getMin"]
```
**Output**
```
-3
0
-2
```

**Explanation:** MinStack minStack = new MinStack();
minStack.push(-2);
minStack.push(0);
minStack.push(-3);
minStack.getMin(); returns -3
minStack.pop();
minStack.top(); returns 0
minStack.getMin(); returns -2
The three returned values are printed one per line.

### Example 2

**Input**
```
operations = ["push 5","push 3","push 7","getMin","pop","getMin"]
```
**Output**
```
3
3
```

**Explanation:** After pushing 5, 3 and 7 the minimum is 3. pop removes 7, and the minimum of the remaining [5,3] is still 3.

---

Solved on [AlgorithmXlr8.io](https://algorithmxlr8.io/solve-dsa/min-stack).