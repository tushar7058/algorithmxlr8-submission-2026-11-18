def main():
    s = input()
    chars = list(s)
    vowels = ['a','e','i','o','u','A','E','I','O','U']
    left = 0
    right = len(chars)-1
    while left < right :
        if chars[left] not in vowels:
            left+=1
        elif chars[right] not in vowels:
            right-=1
        else:
            # Swap characters at left and right positions
            chars[left] , chars[right] = chars[right] , chars[left] 
            left+=1
            right-=1

    # Convert list back into string and print
    print(''.join(chars))

if __name__ == "__main__":
    main()
