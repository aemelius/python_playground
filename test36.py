def get_subs(s, l, sysout):
    ###54if len(s)==l:
    #    return set([s])
    subs=[]
    for i in range(0, len(s)):
        if i+l<len(s)+1:
            subs.append(s[i:i+l])
    return set(subs)
            
def get_common_subs(input, l, sysout):
    subs=[]
    for i in input:
        current_subs=get_subs(i, l, sysout)
        #print('current subs: {}'.format(current_subs))
        subs.append(current_subs)

    return set.intersection(*subs)  # WHY?!?!?? https://stackoverflow.com/questions/2541752/best-way-to-find-the-intersection-of-multiple-sets
    


def main():
    sysout=[]
    input=['asdasdbed', 'klklklklklbedkjkjkjkj', 'xcxcxcxcxxcxcxcxbedxcxc']
    
    max_length=len(sorted(input, key=lambda x: len(x))[0])
    
    result=None
    for i in range(max_length, -1, -1):
        common_subs=get_common_subs(input, i, sysout)
        sysout.append(common_subs)
        if len(common_subs)>0:
            result=list(common_subs)[0]
            break
            
        #if len(set.intersection(*[set(x) for x in subs])):
        #    gotit=True
   


    print(result)


if __name__ == "__main__":
    main()
