def main():
    s = input().strip()
    t = input().strip()

    i = 0
    j = 0

    while j<len(t) and i<len(s):
        # check both are mathces
        if s[i] == t[j]:
            i+=1
        j+=1
        
    if i == len(s):
        print("true")
    else:
        print("false")
        

if __name__ == "__main__":
    main()
