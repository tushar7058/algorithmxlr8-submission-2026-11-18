
def main():
    s = input().strip()
    t = input().strip()

    st1 = []
    st2 = []

    # Process first string
    for ch in s:
        if ch == "#":
            if st1:
                st1.pop()
        else:
            st1.append(ch)

    # Process second string
    for ch in t:
        if ch == "#":
            if st2:
                st2.pop()
        else:
            st2.append(ch)

    # Compare final strings
    if st1 == st2:
        print("true")
    else:
        print("false")

if __name__ == "__main__":
    main()
