<p align="center"><img src="https://algorithmxlr8.io/logo-mark.png" width="56" alt="AlgorithmXlr8.io logo" /></p>
<h3 align="center">AlgorithmXlr8.io</h3>
<p align="center"><sub>Solved and synced automatically from <a href="https://algorithmxlr8.io">AlgorithmXlr8.io</a></sub></p>

---

# Number of Recent Calls

**Difficulty:** `Easy`

## Problem

You have a RecentCounter class which counts the number of recent requests within a certain time frame.

Implement the RecentCounter class:
- RecentCounter() initializes the counter with zero recent requests.
- int ping(int t) adds a new request at time t, where t represents some time in milliseconds, and returns the number of requests that have happened in the past 3000 milliseconds (including the new request). Specifically, return the number of requests that have happened in the inclusive range [t - 3000, t].

It is guaranteed that every call to ping uses a strictly larger value of t than the previous call. A request made at exactly t - 3000 still counts. A request made earlier than that no longer counts, and it never counts again for any later ping because t only grows.

Input format: The first line contains an integer n, the number of calls to ping. The second line contains n space-separated integers, the values of t passed to ping in call order. A new counter is created before the first call.

Output format: Print n lines. Line i contains the value returned by the i-th call to ping.

## Examples

### Example 1

**Input**
```
pings = [1,100,3001,3002]
```
**Output**
```
[1,2,3,3]
```

**Explanation:** ping(1): requests = [1], range is [-2999,1], return 1. ping(100): requests = [1,100], range is [-2900,100], return 2. ping(3001): requests = [1,100,3001], range is [1,3001], return 3. ping(3002): requests = [1,100,3001,3002], range is [2,3002], so the request at time 1 falls out and the answer is 3.

### Example 2

**Input**
```
pings = [1,2,3,4]
```
**Output**
```
[1,2,3,4]
```

**Explanation:** All four requests are within 3000 milliseconds of each other, so every ping counts all requests made so far: 1, 2, 3 and 4.

---

Solved on [AlgorithmXlr8.io](https://algorithmxlr8.io/solve-dsa/number-of-recent-calls).