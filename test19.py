def first_occurrence(input, item):
    for i in range (0, len(input)):
        if input[i]==item:
            return   len(input)-i # OCCHIO! return i vs return len()
    return -1
        


# don't remember the newton algorithm
def main():
    input=['a', 'a', 'b', 'b', 'b', 'b', 'c', 'c', 'c', 'c']
    
    frequencies={}
    for item in input:
        if item not in frequencies:
            frequencies[item]=1
        else:
            frequencies[item]=frequencies[item]+1
            
    #item: (k,v), a tuple
    ordered = {k:v for k,v in sorted(frequencies.items(), key=lambda item: (item[1], first_occurrence(input, item[0])), reverse=True)}
            

    print(ordered)

if __name__ == "__main__":
    main()
