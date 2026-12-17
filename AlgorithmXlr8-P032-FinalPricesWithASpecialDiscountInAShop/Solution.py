
def main():
    n = int(input())
    prices = list(map(int, input().split()))

    # Stack stores indices, not prices
    stack = []

    # Copy original prices to preserve items without discounts
    answer = prices.copy()

    # Traverse from right to left
    for i in range(len(prices) - 1, -1, -1):
        # Remove elements greater than current price
        # They cannot be valid discounts
        while stack and prices[stack[-1]] > prices[i]:
            stack.pop()
        # If stack is not empty, top is the first
        # smaller or equal price to the right
        if stack:
            discount = prices[stack[-1]]

            # Calculate final price
            answer[i] = prices[i] - discount

        # Push current index for earlier elements
        stack.append(i)

    # Print final prices
    print(answer)


if __name__ == "__main__":
    main()
