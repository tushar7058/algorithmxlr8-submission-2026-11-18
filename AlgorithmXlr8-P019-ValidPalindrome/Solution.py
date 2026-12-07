def main():
    s = input().strip()

    # Keep only alphanumeric characters and convert to lowercase
    cleaned = ""

    for char in s:
        if char.isalnum():
            cleaned += char.lower()

    reverse = cleaned[::-1]

    if cleaned == reverse:
        print("true")
    else:
        print("false")


if __name__ == "__main__":
    main()
