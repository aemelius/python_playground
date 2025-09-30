def main():
    input="""5
-5 +3 -3 -4 -6"""

    temperatures=[int(x) for x in input.split('\n')[1].split(' ')]
    
    
    counter=0
    for item in temperatures:
        if item<0:
            counter=counter+1


    
    result = str(counter)
        

    print(result)

if __name__ == "__main__":
    main()
    
    
    
    
    
    
    
