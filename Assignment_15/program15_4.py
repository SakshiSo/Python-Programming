# 4. Write a lambda function using reduce() which accept a list of numbers and returns addition of all elements
from functools import reduce 

Add = lambda A, B : A + B

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   lambda
# //  Input           :   List
# //  Output          :   Integer 
# //  Description     :   Accept list of numbers from user and print addition of all elements
# //  Date            :   28/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    Data = list(map(int,input("Enter elements : ").split()))

    FData = reduce(Add, Data)

    print("Addition of all elements in List is : ", FData)


# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()