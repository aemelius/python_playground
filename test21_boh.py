# not very clear


def purge(scores, how_many):
    scores_map={}
    for i in range(0, len(scores)):
        scores_map[i]=scores[i]
    # return indexes
    ordered_scores_map={k:v for k,v in sorted(scores_map.items(), key=lambda x: (x[1], x[0]) )}
    
    items= list(ordered_scores_map.items())[0:how_many]
    indexes = sorted([x[0] for x in items])
    
    result=list(scores)
    for i in indexes:
        result[i]=0
    
    return result
    

def get_efficiency(scores):
    print(scores)
    total=sum(scores)
    non_zeros=0
    for i in range(0, len(scores)):
        if scores[i]!=0:
            non_zeros=non_zeros+1
    return total/non_zeros


def main():
    #score[id]: score for employee id
    scores=[2,4,15,6,7, 10,12,2,15,16]
    weak_size=4
        


    
    purged_scores=None
    purged_scores=purge(scores, weak_size)
    
    efficiency=get_efficiency(scores)
    print(efficiency)


    efficiency=get_efficiency(purged_scores)
    
    
    
    
    
    
    

            

    print(efficiency)

if __name__ == "__main__":
    main()
