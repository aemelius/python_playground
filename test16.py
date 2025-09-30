
def lefty(input, i):
    if i==0:
        return ''
    else:
        return input[0:i]
        
def righty(input, i):
    if i==len(input)-1:
        return ''
    else:
        return input[i+1: len(input)]
    
    

def identify_missing_char(input, corrupted):
    for i in range(0, len(input)):
        if lefty(input,i)+righty(input,i)==corrupted:
            return input[i]
    return None
        

def main():
    input='ajfsdhkfsjdhfkjshdkfjshdkfjhsdf'
    corrupted='ajfsdhkfsjdhfjshdkfjshdkfjhsdf' #removed a k
    

    print(identify_missing_char(input, corrupted))


if __name__ == "__main__":
    main()
