# 8. Write a lambda function which accepts two numbers and return addition

Add = lambda A, B : A + B 

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   lambda
# //  Input           :   Integer
# //  Output          :   Integer 
# //  Description     :   Accept two number from user and print its addition
# //  Date            :   27/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    iRet = Add(No1, No2)

    print("Addition is :", iRet)

# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()