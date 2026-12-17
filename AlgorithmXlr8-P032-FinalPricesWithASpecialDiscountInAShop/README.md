<p align="center"><img src="https://algorithmxlr8.io/logo-mark.png" width="56" alt="AlgorithmXlr8.io logo" /></p>
<h3 align="center">AlgorithmXlr8.io</h3>
<p align="center"><sub>Solved and synced automatically from <a href="https://algorithmxlr8.io">AlgorithmXlr8.io</a></sub></p>

---

# Final Prices With a Special Discount in a Shop

**Difficulty:** `Easy`

## Problem

You are given an integer array prices where prices[i] is the price of the i-th item in a shop.

There is a special discount for items in the shop. If you buy the i-th item, then you will receive a discount equivalent to prices[j] where j is the minimum index such that j > i and prices[j] <= prices[i]. Otherwise, you will not receive any discount at all.

In other words, the discount of an item is the price of the first item to its right that costs the same or less. Items with no such item to their right keep their full price.

Return an integer array answer where answer[i] is the final price you will pay for the i-th item of the shop, considering the special discount.

Input format: the first line is n, the number of items. The second line has the n prices separated by spaces.

Output format: print the n final prices on one line, separated by spaces.

## Examples

### Example 1

**Input**
```
prices = [8,4,6,2,3]
```
**Output**
```
[4,2,4,2,3]
```

**Explanation:** For item 0 with price 8 the first later price <= 8 is 4, so it costs 8 - 4 = 4. For item 1 with price 4 the first later price <= 4 is 2 (6 is too high), so it costs 2. For item 2 with price 6 the discount is 2, so it costs 4. Items 3 and 4 have no later price that is low enough, so they cost 2 and 3.

### Example 2

**Input**
```
prices = [1,2,3,4,5]
```
**Output**
```
[1,2,3,4,5]
```

**Explanation:** Every later price is higher, so no item gets a discount.

### Example 3

**Input**
```
prices = [10,1,1,6]
```
**Output**
```
[9,0,1,6]
```

**Explanation:** 10 gets a discount of 1 and costs 9. The first 1 is followed by another 1, which is <= 1, so it costs 0. The second 1 and the 6 have no qualifying item after them.

---

Solved on [AlgorithmXlr8.io](https://algorithmxlr8.io/solve-dsa/final-prices-with-a-special-discount-in-a-shop).