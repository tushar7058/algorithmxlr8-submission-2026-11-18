def main():
    s = input().strip()

    stack = []

    for ch in s:

        if stack and stack[-1] == ch:
            stack.pop()

        else:
            stack.append(ch)

    if stack:
        print("".join(stack))
    else:
        print("(empty)")


if __name__ == "__main__":
    main()