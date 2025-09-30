import itertools

def main():
    volume=1000

    critical_mass=256

    flasks=[25,35,60,68,100,255,356]
    
    indexes=[None] * len(flasks)
    for i in range(0, len(flasks)):
        indexes[i]=i
    print(indexes)

    options=[]
    for i in range(0, len(indexes)):
       current_combinations=itertools.combinations(indexes, i)
       for current_combination in current_combinations:
           options.append(current_combination)

    values={}
    for o in range(0, len(options)):
        mass=0
        for index in options[o]:
            mass=mass+flasks[index]
        if mass<= critical_mass:
            values[o]=mass
    

    values_sorted={k:v for k,v in sorted(values.items(), key=lambda keypair: keypair[1], reverse=True )}
   
    result=[]
    for k,v in values_sorted.items():
        result.append(options[k])
 
    print(result)
            
        

    

    #print(str(counter))

if __name__ == "__main__":
    main()
