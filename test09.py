def next_state(lights):

    result= [None] * len(lights)
    lights[0]=0
    lights[len(lights)-1]=0

    print(lights)
    for i in range(0, len(lights)):
        if i== len(lights)-1:
            result[i]=0
            return result
        
        if i==0:
            result[i]=0
        else:
            if lights[i-1]==lights[i+1]:
                result[i]=0
            else:
                result[i]=1

def main():
    result=None
    number_of_lights=8
    initial_status=[1,1,1,0,1,1,1,1]
    days=2
    
    

    current = initial_status
    for i in range(0, 2):
        current = next_state(current)

    print(current)


if __name__ == "__main__":
    main()
