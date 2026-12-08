def main():
    n, target = map(int, input().split())
    # Add a dummy element (0) at index 0 so your actual inputs start at index 1
    numbers = [0] + list(map(int, input().split()))

    for i in range(1 , len(numbers)):
        for j in range(i+1 , len(numbers)):
            if numbers[i] + numbers[j] == target:
                print([i ,j])


if __name__ == "__main__":
    main()
