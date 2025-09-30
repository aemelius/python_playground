import itertools

def tuple_to_string(t):
   return ''.join([str(x) for x in t])

def check(arrangement, requirements):
    
    # sit i
    for i in range(0, len(arrangement)):
        dude=arrangement[i]

        previous = len(arrangement)-1 if i==0 else i-1

        next= 0 if i==len(arrangement)-1 else i+1
        
        neighbours=set([arrangement[previous], arrangement[next]])
 

        if requirements[dude] not in neighbours :
            return False
    return True

def main():
    how_many=4
    # index is employee id
    requirements=[1,2,3,0]
    how_many=len(requirements)
    
    # sid is sit id
    seed_arrangement=[]
    for i in range(0, how_many):
        seed_arrangement.append(i)
    
        
        
    
    options=list(itertools.permutations(seed_arrangement))
    
    valid_options=[option for option in options if check(option, requirements)]
    
    valid_options=sorted([tuple_to_string(x) for x in valid_options])
    
    

    

    #valid_options=sorted(valid_options, key=lambda x: "".join([str(y) for y in x]))
    
    
        
    


    print(valid_options[0])


if __name__ == "__main__":
    main()
