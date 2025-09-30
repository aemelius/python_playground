import itertools

def expand_segment(interval):
    result=[]
    for i in range(interval[0], interval[1]+1):
        result.append(i)
    return result
    
    
def touch(points, expanded_segments, sysout):
    print('expanded_segments: {}'.format(expanded_segments))
    result=list(expanded_segments)
    for point in points:
        for i in range(0, len(result)):
            if result[i] is not None and  point in result[i]:
                result[i]=None
    return result
    
def complete(points, expanded_segments, sysout):
    for item in touch(points, expanded_segments, sysout):
        if item is not None:
            return False
    return True
    

def main():
    segments=[[1,4], [3,5], [6,8]]
    sysout=[]
    
    expanded_segments=[set(expand_segment(x)) for x in segments]
    
    
    points=sorted(list(set.union(*expanded_segments)))
    
    indexes=[]
    for i in range(0, len(points)):
        indexes.append(i)

    last_option_considered=()
    done=False
    options=[]
    for i in range(0, len(points)):
        if not done:
            options = list(itertools.combinations(indexes, i))
            for option in options:
                last_option_considered=option
                if complete(option, expanded_segments, sysout):
                    done=True
                    break

    
    
  
    print(last_option_considered)


if __name__ == "__main__":
    main()
