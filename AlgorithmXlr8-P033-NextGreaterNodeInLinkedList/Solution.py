def main():
    n = int(input())
    values = list(map(int, input().split()))

    # Write your solution here.
    # Build the linked list from values. For each node, find the value
    # of the next node with a strictly larger value, or 0 if none
    # exists. A monotonic decreasing stack of indices resolves all of
    # them in one pass. Print the results space-separated.

    stack = [] #Monotonic stack 
    # initilize array with 0 
    answer = [0]*n

    for i in range(n):
        # Find next greater element for pending indices
        while stack and values[i] > values[stack[-1]]:
         # Get the index from the top
            index = stack.pop()
         # Update its next greater element
            answer[index] = values[i]
    
     # Push current index into stack
        stack.append(i)
    
    print(answer)


if __name__ == "__main__":
    main()
