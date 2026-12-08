def main():
    n = int(input())
    height = list(map(int, input().split()))

    best =0
    lenheight = len(height)
    for i in range(lenheight):
        for j in range(i+1 , lenheight):
            width = j-i
            area = width*min(height[i],height[j])
            best = max(best, area)
    return best


if __name__ == "__main__":
    print(main())
