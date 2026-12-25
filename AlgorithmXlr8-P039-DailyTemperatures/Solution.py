def main():
    n = int(input())
    temps = list(map(int, input().split()))

    # Initialize an empty stack
    empstack = []

    # Initialize a result array with all zeros
    result = [0] * len(temps)

    # Traverse the temperatures using indices
    for i in range(len(temps)):

        # Get the current temperature
        current_temp = temps[i]

        # Check for warmer temperature
        while empstack and current_temp > empstack[-1][0]:

            prev_temp, prev_index = empstack.pop()

            # Calculate waiting days
            waiting_day = i - prev_index

            # Update result array
            result[prev_index] = waiting_day

        # Push current temperature and index
        empstack.append((current_temp, i))

    print("[" + ",".join(map(str, result)) + "]")


if __name__ == "__main__":
    main()