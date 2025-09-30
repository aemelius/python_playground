def rotate(sequence):
    result=[]
    result.append(sequence[len(sequence)-1])
    for i in range(0, len(sequence)):
        result.append(sequence[i])
    return result
        

def main():
    input=[7,43,12,4,13,78, 6,1]
    rotating_num=4
    to_be_rotated=[]
    for i in range(0, rotating_num):
        to_be_rotated.append(input[i])
        
    to_be_sorted=[]
    for i in range(rotating_num, len(input)):
        to_be_sorted.append(input[i])
    
    result = rotate(to_be_rotated)+sorted(to_be_sorted, reverse=True)

    print(result)


if __name__ == "__main__":
    main()
