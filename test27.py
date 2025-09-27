def main():
    landmarks=[2,4,,8,90]
    
    #assuming at least 3 landmarks, otherwise the problem is trivial
    result=None
    largest_plot=0
    for i in range(0,len(landmarks)-1):
        current_plot=landmarks[i+1]-landmarks[i]
        if current_plot>largest_plot:
            result=i
            largest_plot=current_plot



    print("The landmarks are {} and {}, as they are {} units distant".format(result, result+1, largest_plot))

if __name__ == "__main__":
    main()
