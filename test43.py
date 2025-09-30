def main():
    a="afhafaffsdfsdfsdfsdafsdfsdfaf"
    b='af'

    counter=0
    
    for i in range(0, len(a)-len(b)+1):
        if a[i: i+len(b)]==b:
            counter=counter+1
    print(counter)
    
    

if __name__ == "__main__":
    main()
