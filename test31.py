def main():
    sculptures=[3,4,5]
    
    s_prices=[100, 200, 300]
    
    paintings=[3,5,5,6,6]
    
    p_prices=[100,200,300,200,200]
    
    
    
    options=[]
    for i in range(0,len(sculptures)):
        for k in range(0,len(paintings)):
            options.append((i,k))
            
    options=sorted(options, key=lambda x: sculptures[x[0]]+paintings[x[1]] ,reverse=True)
    
    prices=[]
    for option in options:
        prices.append(s_prices[option[0]]+p_prices[option[1]])
    
            

    print(sorted(prices, reverse=True))

if __name__ == "__main__":
    main()
