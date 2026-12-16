def main():
    s = input().strip()

    depth = 0
    result = []

    for i in range(len(s)):
        if s[i] == "(":
            if depth > 0:
                result.append(s[i])
            depth += 1
        else:
            depth -= 1
            if depth > 0:
                result.append(s[i])
    answer = "".join(result)
    if answer:
        print(answer)
    else:
        print("(empty)")

if __name__ == "__main__":
    main()