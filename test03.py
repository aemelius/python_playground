def main():
    #days and products
    input="""3 4
100 198 333 323
122 232 221 111
222 565 245 764"""

    input_lines= input.split('\n')


    days_num=input_lines[0].split(' ')[0]
    products_num=input_lines[0].split(' ')[1]
    
    # strip out the first line
    days=input_lines[1:]
    
    result=[]
    

    for day_index in range(0, len(days)):
        current_day=[ int(x) for x in days[day_index].split(' ')]
        result.append(max(current_day))
        


    
    
    

    

    print(result)

if __name__ == "__main__":
    main()
    
    
