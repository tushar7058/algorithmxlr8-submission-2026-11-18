<p align="center"><img src="https://algorithmxlr8.io/logo-mark.png" width="56" alt="AlgorithmXlr8.io logo" /></p>
<h3 align="center">AlgorithmXlr8.io</h3>
<p align="center"><sub>Solved and synced automatically from <a href="https://algorithmxlr8.io">AlgorithmXlr8.io</a></sub></p>

---

# Evaluate Reverse Polish Notation

**Difficulty:** `Medium`

## Problem

You are given an array of strings tokens that represents an arithmetic expression in a Reverse Polish Notation (postfix notation).

Evaluate the expression. Return an integer that represents the value of the expression.

Note that:
- The valid operators are '+', '-', '*', and '/'.
- Each operand may be an integer or another expression.
- The division between two integers always truncates toward zero.
- There will not be any division by zero.
- The input represents a valid arithmetic expression in a reverse polish notation.
- The answer and all the intermediate calculations can be represented in a 32-bit integer.

In postfix notation an operator comes after its two operands: the operator applies to the two most recent values, with the earlier one as the left operand. For example "4 13 5 / +" means 4 + (13 / 5).

Input format: the first line is n, the number of tokens. The second line has the n tokens separated by spaces.

Output format: print a single integer, the value of the expression.

## Examples

### Example 1

**Input**
```
tokens = ["2","1","+","3","*"]
```
**Output**
```
9
```

**Explanation:** ((2 + 1) * 3) = 9.

### Example 2

**Input**
```
tokens = ["4","13","5","/","+"]
```
**Output**
```
6
```

**Explanation:** (4 + (13 / 5)) = 4 + 2 = 6, since 13 / 5 truncates to 2.

### Example 3

**Input**
```
tokens = ["10","6","9","3","+","-11","*","/","*","17","+","5","+"]
```
**Output**
```
22
```

**Explanation:** ((10 * (6 / ((9 + 3) * -11))) + 17) + 5 = ((10 * (6 / -132)) + 17) + 5 = ((10 * 0) + 17) + 5 = 22, because 6 / -132 truncates to 0.

---

Solved on [AlgorithmXlr8.io](https://algorithmxlr8.io/solve-dsa/evaluate-reverse-polish-notation).