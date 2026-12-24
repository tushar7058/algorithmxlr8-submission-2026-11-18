<p align="center"><img src="https://algorithmxlr8.io/logo-mark.png" width="56" alt="AlgorithmXlr8.io logo" /></p>
<h3 align="center">AlgorithmXlr8.io</h3>
<p align="center"><sub>Solved and synced automatically from <a href="https://algorithmxlr8.io">AlgorithmXlr8.io</a></sub></p>

---

# Moving Average from Data Stream

**Difficulty:** `Easy`

## Problem

Given a stream of integers and a window size, calculate the moving average of all integers in the sliding window.

Implement the MovingAverage class:
- MovingAverage(int size) Initializes the object with the size of the window size.
- double next(int val) Returns the moving average of the last size values of the stream.

When fewer than size values have arrived so far, the average is taken over all the values seen so far. Once the window is full, each new value pushes the oldest value out of the window, so the average always covers the most recent size values. The average is a real number and is not rounded down.

On this site the whole stream is given at once: create a MovingAverage with the given size, then call next once for every value in stream order and print each returned average.

Input format: The first line contains two integers size and n, the window size and the number of values in the stream. The second line contains n space-separated integers, the values passed to next in order.

Output format: Print n lines. The ith line is the value returned by the ith call to next, printed with exactly 5 digits after the decimal point (rounded, as printf with %.5f does).

## Examples

### Example 1

**Input**
```
size = 3, stream = [1,10,3,5]
```
**Output**
```
[1.00000,5.50000,4.66667,6.00000]
```

**Explanation:** next(1) = 1 / 1 = 1.0. next(10) = (1 + 10) / 2 = 5.5. next(3) = (1 + 10 + 3) / 3 = 4.66667. next(5) = (10 + 3 + 5) / 3 = 6.0, because the window holds only the last 3 values and 1 has left it.

### Example 2

**Input**
```
size = 2, stream = [4,8,6,2]
```
**Output**
```
[4.00000,6.00000,7.00000,4.00000]
```

**Explanation:** next(4) = 4 / 1 = 4.0. next(8) = (4 + 8) / 2 = 6.0. next(6) = (8 + 6) / 2 = 7.0. next(2) = (6 + 2) / 2 = 4.0.

---

Solved on [AlgorithmXlr8.io](https://algorithmxlr8.io/solve-dsa/moving-average-from-data-stream).