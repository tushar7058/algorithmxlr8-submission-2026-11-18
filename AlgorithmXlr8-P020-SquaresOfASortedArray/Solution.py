def main():
    n = int(input())
    nums = list(map(int, input().split()))

    square_arr = []
    for i in range(len(nums)):
        squredele= nums[i]*nums[i]
        square_arr.append(squredele)
        i+=1

    # sort the list
    square_arr.sort()
    # print the list
    print("[" + ",".join(map(str, square_arr)) + "]")

if __name__ == "__main__":
    main()