import math
def is_perfect_square(n):
            if n < 0:
                return False  # Perfect squares are non-negative
            int_sqrt = math.isqrt(n)
            return int_sqrt * int_sqrt == n



# don't remember the newton algorithm
def main():
    num_of_cust=6
    bills=[4,16,49, 64, 122343]
    
    
    perfects=set()
    for i in range(1, 100):
        perfects.add(i*i)
        
    result=len([x for x in bills if is_perfect_square(x)])
    
    
    

    print(result)

if __name__ == "__main__":
    main()
