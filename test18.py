def is_prime(n):
  for i in range(2,n):
    if (n%i) == 0:
      return False
  return True



def main():
    num_of_cust=6
    scores=[4,5,49, 64, 122343, 7]
    
    result=len([x for x in scores if is_prime(x)])
    
    

    
    
    

    print(result)

if __name__ == "__main__":
    main()
