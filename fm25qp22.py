#sample arrays for the program - not necessary to make in the question
#I just wanted some test cases 

#1D array - MemberID

MemberID = ["A738", "B743", "C982", "D444"]

#2D Array - Name

Name = [["Jane", "Doe"], ["John", "Smith"], ["Rachel", "Lynn"], ["Jacob", "Carter"]]

#functions for all of the features

def InputCode():
    while True:
        NewID = input("Enter the new member ID: ")

        if len(NewID) > 6:
            print("ID must be 6 characters or less")
            continue

        if NewID in MemberID:
            print("A match is detected. Please enter the new code")
            continue

        break  

    NewFName = input("Enter the first name: ")
    NewLName = input("Enter the last name: ")

    MemberID.append(NewID)
    Name.append([NewFName, NewLName])


def OutputCode():
    for row in range(0, len(MemberID)):
        print("Name:", Name[row][0], Name[row][1])
        print("ID:" MemberID[row])



#use while loop for the main menu
Flag = True
while Flag:
    print("1 to input new names and 2 to output. -1 to break")
    UChoice = int(input("Enter the menu choice: "))
    if UChoice == 1:
        InputCode()
    elif UChoice == 2:
        OutputCode()
    elif UChoice == -1:
        print("Thanks for using the menu")
        Flag = False
    else:
        print("Invalid choice. Try again")
