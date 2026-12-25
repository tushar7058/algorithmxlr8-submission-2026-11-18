def main():
    n = int(input())
    tokens = input().split()

    # Write your solution here.
    # Evaluate the postfix (Reverse Polish Notation) expression using a
    # stack: numbers push directly; an operator pops b then a, and
    # pushes (a OP b). Division truncates toward zero. Print the final
    # result.

    stck = []

    for val in range(len(tokens)):
        token = tokens[val]
        if token in ["+", "-", "*", "/"]:
            right = stck.pop()
            left = stck.pop()

            if token == "+":
                result = left+right
            elif token == "-":
                result = left - right
            elif token == "*":
                result = left *right
            elif token == "/":
                result = int(left /right)

            stck.append(result)
        else:
            stck.append(int(token)) 
    return stck[-1]

if __name__ == "__main__":
    print(main())