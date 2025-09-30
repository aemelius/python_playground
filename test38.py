
def get_corners(matrix, n):
    result=[]
    if n>len(matrix) or n>len(matrix[0]):
        return result
    for i in range(0, len(matrix[0])-n+1):
        for j in range(0, len(matrix)-n+1):
            result.append([i,j])
    return result

def get_square(matrix, corner, n):
    result= [ [None]*n for i in range(n)]
    for i in range(corner[0], corner[0]+n):
        for j in range(corner[1], corner[1]+n):
            result[i-corner[0]][j-corner[1]]=matrix[i][j]
    return result

def is_palindrome(matrix):
    print('check palindrome: {}'.format(matrix))
    n=len(matrix)
    for i in range(0, n):
        for j in range(0, n):
            if not matrix[i][j]==matrix[n-1-i][n-1-j]:
                return False
    print('Found palindrome {}'.format(matrix))
    return True




#len(matrix(0))=4

#n=-0,1,2 -> upper limit 3 included



# 0 0 0 0
# 0 0 0 0 
# 0 0 0 0
        

def main():
    
    matrix=[[2,1,1],
            [3,1,1],
            [2,3,4]]
    

    found=False
    last_size=-1
    for n in range(min(len(matrix), len(matrix[0])), 0, -1 ):
        print('Testing n: {} '.format(n))
        if not found:
            last_size=n
            corners=get_corners(matrix, n)
            squares = [get_square(matrix, x, n) for x in corners]
            
            for square in squares:
                if is_palindrome(square):
                    found=True
                    break
            
    

    result=None    
    #print(get_square(matrix,[0,1],2))
    #print(is_palindrome(get_square(matrix,[0,1], 2)))
    print(last_size)

if __name__ == "__main__":
    main()
