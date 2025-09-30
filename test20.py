
def main():
    input='askdjhaksjhasDSDSASDjhKSJDHAKSJHKJASKDJSDHAKSJHKAJSE'
    
    black_set=set(list('aeiouAEIOU'))
    output=[]
    for item in input:
        if item not in black_set:
            output.append(item)
            

    print(''.join(output))

if __name__ == "__main__":
    main()
