import itertools


def get_zero_indexes(stages):
    zero_indexes=[]
    for i in range(0,len(stages)):
        if stages[i]==0:
            zero_indexes.append(i)
    return zero_indexes

def get_max_consecutives_ones(stages):
    max_length=0
    current=0
    for item in stages:
        if item==1:
            current=current+1
            if current>max_length:
                max_length=current
        else:
            current=0
    return max_length

def turnon(stages, option):
    result=list(stages)
    for index in option:
        result[index]=1
    return result





def main():
    #score[id]: score for employee id
    stages=[1,0,0,1,1, 0,1,0,1,0,0,1]
    swaps=3

    zero_indexes=get_zero_indexes(stages)



    options=list(itertools.combinations(zero_indexes, swaps))

    outcomeindex_maxsequence={}
    maximus=0
    for i  in range(0,len(options)):
        swapped_outcome=turnon(stages, options[i])
        current_max=get_max_consecutives_ones(swapped_outcome)
        if current_max>maximus:
            maximus=current_max

        outcomeindex_maxsequence[i]=get_max_consecutives_ones(swapped_outcome)
        
    #indexes of best options, with maximum number of consecutives ones
    best_options=list({k:v for k,v in outcomeindex_maxsequence.items() if v==maximus}.keys())
    
    
        





    print(best_options)

if __name__ == "__main__":
    main()
