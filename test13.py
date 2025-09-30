def main():
    input="asdfghjklaqwertyui"
    
    result= [x for x in list(input) if x not in set(['a', 'e', 'i', 'o', 'u'])]

    print("".join(result))


if __name__ == "__main__":
    main()
