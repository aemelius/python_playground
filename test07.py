def get_longest_inner_substring(input_string, character):
    
    if input_string == None or len(input_string)==0:
        return 0
        
    current_longest_length=0
    
    current_substring=[]
    for i in range(1, len(input_string)-1):
        if input_string[i]==character:
            current_substring.append(character)
        else:
            current_substring=[]
        
        if len(current_substring)>current_longest_length:
            current_longest_length= len(current_substring)
    return current_longest_length



def main():
    input="""11110101000000000"""
    result=None


    print(max(get_longest_inner_substring(input,'0'), get_longest_inner_substring(input,'1')))

if __name__ == "__main__":
    main()
    
    
    
    
    
    
    
