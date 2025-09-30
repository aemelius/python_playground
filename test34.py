def trans(input, target, number, steps_so_far, path, sysout):
    #sysout.append("""NEW CALL on input {}""".format(input))
    
    
    
    if input==target:
        return steps_so_far, path,  sysout

    input=list(input)
    
    
    

    
    # starting points of strings to be reverted
    indexes=[]
    for i in range(0, len(input)-number+1):
        indexes.append(i)

    
    subs=[]
    for i in indexes:
        input=list(input)
        print('Input: {}'.format(input))
        temp=input[i:i+number] # to be reverted

        reverted_temp=list(reversed(temp))

        temp_index=0
        for k in range(i,i+number):
            input[k]=reverted_temp[temp_index]
            temp_index=temp_index+1
        path2=list(path)
        path2.append([i,number])
        current, pathoutput, _ =trans(input, target, number+1, steps_so_far+1, path2,  sysout)
        #sysout.append('Child: {}'.format(current))
        if current>=0:
            subs.append([i, current, pathoutput])
    
    # it can be that this path doesn't lead to a solution!
    subs=[x for x in subs if x[1]>0]
    
    subs=sorted(subs, key=lambda x: x[1])
    
    if len(subs)>0:
        next_step=subs[0]
        #sysout.append('FOUND A PATH')
        #sysout.append('subs: {}\n'.format(subs))
        return steps_so_far+subs[0][1], next_step[2], sysout
    else:
        return -1, path, sysout  # no path leads to solution
        

    



def main():
    input='0011'
    target='1001'
    
    
    
    result=trans(list(input), list(target), 2, 0, [], [])
    
    print(result)

if __name__ == "__main__":
    main()
