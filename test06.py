def main():
    input="""340850746"""
    result=None


    is_negative=input.startswith('-')
    
    # immutable 
    input_digits=input.replace('-', '')

    ordered=sorted(list(input_digits), reverse=is_negative)
    
    how_many_0=ordered.count('0')
    
    ## remove all 0s and squeeze them after first position
    
    #inplace
    result_no_zeros=[x for x in ordered if x != '0']
    
    # squeeze zeros in
    # range does not include right value!
    for i in range (0,how_many_0):
        # insert modifies IN PLACE
        result_no_zeros.insert(1, '0')

    result=int(''.join(result_no_zeros))

    print(result)

if __name__ == "__main__":
    main()
    
    
    
    
    
    
    
