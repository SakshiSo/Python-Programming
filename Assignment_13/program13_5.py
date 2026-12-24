# 3. Write a program which accepts marks and display grade.
# Condition Example: 
    # >= 57 -> Distiction
    # >= 60 -> first Class
    # >= 50 -> Second Class
    # <50 -> Fail

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   DisplayGrade
# //  Input           :   Integer
# //  Output          :   Integer 
# //  Description     :   Print Reverse series of user entered number
# //  Date            :   24/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def DisplayGrade(Marks):
    if(Marks >= 75):
        print("Distiction")
    elif(Marks >= 60):
        print("First Class")
    elif(Marks >= 50):
        print("Second Class")
    else:
        print("Fail")

def main():
    Value = int(input("Enter marks : "))

    DisplayGrade(Value)
    
# ///////////////////////////////////////////////////
# //  Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()