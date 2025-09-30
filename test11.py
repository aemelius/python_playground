def get_howmany_students_chose_this_club(students, clubId):
    counter=0
    for item in list(students):
        if item==clubId:
            counter=counter+1
    return counter

def main():
    
    students_choices='1232238'
    club_of_interest='2'
    
    
    
    print(get_howmany_students_chose_this_club(students_choices, club_of_interest))
    

   


if __name__ == "__main__":
    main()
