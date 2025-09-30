
def main():
    sequence=[1,2,1,4,1,6,7,8]
    capacity=5

    buffer=[]
    # item, added

    misses =0
    for t in range(0, len(sequence)):
        print('incoming {}'.format(sequence[t]))
        if sequence[t] in set(buffer):
            print('    already in buffer')
            continue
        else:
            misses=misses+1
            print('    Miss! Total so far is {}'.format(misses))
            if len(buffer) == capacity:
                print('    Buffer at capacity, removing {}'.format(buffer[0]))
                del buffer[0]
            print('    Adding element {}'.format(sequence[t]))
            buffer.append(sequence[t])
                
                



    print(misses)
            
        

    


if __name__ == "__main__":
    main()
