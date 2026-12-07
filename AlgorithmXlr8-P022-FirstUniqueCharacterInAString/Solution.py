def main():
    s = input().strip()

    hashmapp = {}

    # First loop: Count character frequency
    for char in s:
        if char in hashmapp:
            hashmapp[char] += 1
        else:
            hashmapp[char] = 1

    # Second loop: Find first non-repeating character
    for i in range(len(s)):
        if hashmapp[s[i]] == 1:
            return i

    return -1


if __name__ == "__main__":
    print(main())