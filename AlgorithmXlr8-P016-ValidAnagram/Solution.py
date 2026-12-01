
def main():
    s = input().strip()
    t = input().strip()

    # Step 1: Check length
    if len(s) != len(t):
        print("false")
        return

    # Step 2: Create frequency dictionary
    char_count = {}

    # Step 3: Count characters in s
    for char in s:
        char_count[char] = char_count.get(char, 0) + 1

    # Step 4: Decrease counts using characters in t
    for char in t:
        if char not in char_count:
            print("false")
            return

        char_count[char] -= 1

        if char_count[char] < 0:
            print("false")
            return

    print("true")


if __name__ == "__main__":
    main()
