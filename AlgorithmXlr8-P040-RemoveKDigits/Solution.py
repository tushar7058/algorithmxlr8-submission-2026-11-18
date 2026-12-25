def main():
    num, k = input().split()
    k = int(k)

    # Initialize an empty stack
    empstack = []

    # Traverse each digit
    for i in range(len(num)):

        # Remove larger digits
        while empstack and num[i] < empstack[-1] and k > 0:
            empstack.pop()
            k -= 1

        # Push current digit
        empstack.append(num[i])

    # Handle remaining deletions
    while k > 0:
        empstack.pop()
        k -= 1

    # Convert stack into string
    result = "".join(empstack)

    # Remove leading zeros
    result = result.lstrip("0")

    # Handle empty string
    if result == "":
        print("0")
    else:
        print(result)


if __name__ == "__main__":
    main()