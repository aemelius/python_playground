def main():
    input="""5
2 4 4 56 56
"""
    
    input_values = input.split('\n')
    print(input_values[0])
    print(input_values[1])
    
    input_length=input_values[0]
    input_list=input_values[1].split(' ')
    
    print(input_length)
    print(input_list)
    result=[]

    found = set()
    
    # I have to iterate, because a set looses the order
    for item in input_list:
        if item in found:
            pass
        else:
            found.add(item)
            result.append(item)

    print(result)

if __name__ == "__main__":
    main()
