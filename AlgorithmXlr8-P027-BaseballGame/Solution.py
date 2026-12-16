def main():
    n = int(input())
    # ops = [input().strip() for _ in range(n)]

    # Write your solution here.
    # Process each operation ("C" = remove previous score, "D" = double
    # previous score, "+" = sum of previous two scores, or a direct
    # integer score) using a stack as the running record. Print the sum

    st = [] # stack 

    for i in range(n):
        ops = input()

        if ops == "C":
            popped = st.pop()
        elif ops == "+":
            addition= st[-1]+st[-2]
            st.append(addition)
        elif ops == "D":
            doubled = st[-1]*2
            st.append(doubled)

        else:
            # Convert string into integer and append
            newval = int(ops)
            st.append(newval)
        
    print(sum(st))

if __name__ == "__main__":
    main()
