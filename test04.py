def main():
    input="""3
100 198 333
5
100 198 2324 45 567"""

    list1=[int(x) for x in input.split('\n')[1].split(' ')]
    list2=[int(x) for x in input.split('\n')[3].split(' ')]
    
    
    sym_dif=set(list1) ^ set(list2)
    
    result = str( len(sym_dif))
        

    print(result)

if __name__ == "__main__":
    main()
    
    
    
    
    
    
    
