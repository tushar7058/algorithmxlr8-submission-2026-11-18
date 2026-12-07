def main():
    ransom_note = input().strip()
    magazine = input().strip()

    hassmap = {}
    # Step 1: Count characters in magazine
    for char in magazine:
        hassmap[char] = hassmap.get(char,0)+1

    # Step 2: Check ransom_note characters
    for char in ransom_note:
        if char not in hassmap or hassmap[char] ==0:
            print("false")
            return
         #Use one occurrence of this character
        hassmap[char]-=1
    
    print("true")

    # Write your solution here.
    # Print "true" if ransom_note can be built using only letters available
    # in magazine (each letter of magazine usable at most once), else "false".


if __name__ == "__main__":
    main()
