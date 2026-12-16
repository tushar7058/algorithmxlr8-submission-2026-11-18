
def main():
    m = int(input())
    nums1 = list(map(int, input().split()))

    n = int(input())
    nums2 = list(map(int, input().split()))

    st = []
    greaterelement = {}

    # Process nums2 using monotonic decreasing stack
    for i in range(len(nums2)):

        # Find next greater element for stack elements
        while st and nums2[i] > st[-1]:

            popped = st.pop()

            # Store popped element -> current element
            greaterelement[popped] = nums2[i]

        # Push current element
        st.append(nums2[i])

    # Remaining elements have no next greater element
    while st:
        popped = st.pop()
        greaterelement[popped] = -1

    # Retrieve answers in nums1 order
    ans = []

    for num in nums1:
        ans.append(greaterelement[num])

    print(ans)


if __name__ == "__main__":
    main()
