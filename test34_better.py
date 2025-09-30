def trans(input, target, number, path, sysout):
    #sysout.append("""NEW CALL on input {}""".format(input))
    
    indent=''.join([' ']*4*len(path))

    
    if input==target:
        print(indent+'BINGO, path is {}'.format(path))
        return path,  sysout


    
    

    
    # starting points of strings to be reverted
    indexes=[]
    for i in range(0, len(input)-number+1):
        indexes.append(i)
    

    
    subs=[]
    for i in indexes:
        input2=list(input) #AAAARGHHHHHH rename variables!
        print(indent+'Before: {}'.format(input2))
        temp=list(input2[i:i+number]) # AAAAAAAARGHHHHHHHHH

        reverted_temp=list(reversed(temp))
        if reverted_temp==temp:
            continue
        print(indent+'Change {} - {}'.format(i,number))

        temp_index=0
        for k in range(i,i+number):
            input2[k]=reverted_temp[temp_index]
            temp_index=temp_index+1
            
        print(indent+'After: {}'.format(input2))

    
        path2=list(path)
        path2.append([i,number])
        pathoutput, _ =trans(input2, target, number+1, path2,  sysout)
        if pathoutput is not None:
            subs.append([i, pathoutput])
    
    if len(subs)>0:
        subs=sorted(subs, key=lambda x: len(x[1]))
        next_step=subs[0]
        return next_step[1], sysout
    else:
        return None, sysout  # no path leads to solution



def main():
    input='1101'
    target='1110'
    
    
    
    result=trans(list(input), list(target), 2, [], [])
    
    print(result)

if __name__ == "__main__":
    main()
