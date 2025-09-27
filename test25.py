
def main():
    dancers=['a', 'b', 'c', 'd']
    swaps=[(0,3), (2,3), (1,2), (2,3)]
    k=3
    print(dancers)
    for swap in swaps:
        temp= dancers[swap[0]]
        dancers[swap[0]]=dancers[swap[1]]
        dancers[swap[1]]=temp
        print(dancers)
        
        
    
    result=None

    print(dancers[3])

if __name__ == "__main__":
    main()
