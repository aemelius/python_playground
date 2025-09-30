def main():
    input_p=7
    input_q=10

    # bin prefixes 0b, [2:] slices the first two characters off
    p_binary_string=bin(input_p)[2:]
    q_binary_string=bin(input_q)[2:]

    max_length=max((len(p_binary_string), len(q_binary_string)))
    print(max_length)

    p_binary_string=p_binary_string.zfill( max_length)
    q_binary_string=q_binary_string.zfill(max_length)

    print(p_binary_string)
    print(q_binary_string)
    counter=0
    # range does not include the upper limit
    for i in range(0, len(p_binary_string)):
        if (q_binary_string[i] != p_binary_string[i]):
            counter+=1

    result=counter
    
    print(str(counter))

if __name__ == "__main__":
    main()
