def main():
    n, val = map(int, input().split())
    nums = list(map(int, input().split()))

    newarr = []
    # check if nums is empty 
    if len(nums) ==0:
        return 0
    
    for i in range(len(nums)) :
        if nums[i] != val:
            newarr.append(nums[i])
            i+=1
        
    print(len(newarr))
    print(newarr)
    




if __name__ == "__main__":
    main()
