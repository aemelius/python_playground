
def add_card(card, groups):
    card_set=set(card)
    matches=set()
    for i in range(0, len(groups)):
        if len(groups[i] & card_set)>0:
            matches.add(i)
    new_group=card_set
    for match in matches:
        new_group=new_group|groups[match]
    groups.append(new_group)

    result=[]
    for i in range(0, len(groups)):
        if i not in matches:
            result. append(groups[i])
    return result



def main():
    skills=[2,3,5,7,8,8,9]
    cards=[(1,2), (1,3), (2,3), (5,6)]
    
    groups=[None]*len(skills)
    for i in range(0, len(skills)):
        groups[i]=set([i])
        
    
    for card in cards:
        groups=add_card(card, groups)
        
    topscore=0
    for group in groups:
        current=0
        for index in group:
            current=current+skills[index]
        print("Group {} has score {}".format(group, current))
        if current>topscore:
            topscore=current
            
        
    # find inddexes that are not in any group: they are auto-groups
    


    print(topscore)

if __name__ == "__main__":
    main()
