# 1. Write a lambda function using map() which accept a list of numbers and returns a list of squares of each number

Square = lambda no : no * no

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   lambda
# //  Input           :   List
# //  Output          :   Integer 
# //  Description     :   Accept list of numbers from user and print a list of square of each number
# //  Date            :   28/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    Data = list(map(int,input("Enter elements : ").split()))

    MData = list(map(Square, Data))

    print("Square of each element in List is : ", MData)


# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()