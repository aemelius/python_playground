def main():
    text="sadkjahdogskdjahskAFhskdjhakdogsjdhaksjhdkjashdogkjhdkajshd".lower()
    word="DoG".lower()
    
    
    counter=0
    for i in range(0, len(text)):
        if i+len(word)-1<len(text):
            if text[i:i+len(word)]==word:
                counter=counter+1

    print(counter)

if __name__ == "__main__":
    main()
