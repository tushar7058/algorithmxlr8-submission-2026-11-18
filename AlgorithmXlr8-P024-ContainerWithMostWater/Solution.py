def main():
    n = int(input())
    height = list(map(int, input().split()))

    left , right = 0   , len(height)-1
    best = 0

    while left<right:
        width = right-left
        current_area = width*min(height[left],height[right])
        best = max(best,current_area)

        if height[left]<height[right]:
            left+=1
        else:
            right-=1
    return best
     


if __name__ == "__main__":
    print(main())
