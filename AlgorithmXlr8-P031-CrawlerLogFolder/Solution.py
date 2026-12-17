def main():
    n = int(input())
    logs = [input().strip() for _ in range(n)]

    # Write your solution here.
    # Track a folder-depth counter: "x/" increases depth by 1, "../"
    # decreases depth by 1 (never below 0), "./" leaves it unchanged.
    # Print the final depth (the minimum "../" moves needed to reach
    # the main folder).
    depth = 0
    for i in range(len(logs)):
        # decrease depth
        if logs[i] == "../":
            if depth > 0:
                depth-=1
        elif logs[i] == "./":
            depth = depth
        else:
            depth +=1
    return depth 

if __name__ == "__main__":
    print(main())