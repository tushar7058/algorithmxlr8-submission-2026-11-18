def main():
    s = input().strip()

    # Write your solution here.
    # Determine if s (containing only '(', ')', '{', '}', '[', ']') is
    # validly matched and nested. Print "true" or "false".

    st = []
     
    pairs = {
    ')': '(',
    '}': '{',
    ']': '['
    }    
    # loop over the s 
    for char in s:
        # push every opeinig bracket
        if char in '({[':
            st.append(char)
        # Closing bracket: check matching
        else:
            if not st or st[-1] != pairs[char]:
                print("false")
                return 
            st.pop()

    # Check if any opening brackets remain
    if not st:
        print("true")
    else:
        print("false")

if __name__ == "__main__":
    main()


