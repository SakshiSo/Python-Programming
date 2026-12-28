# 9. Write a lambda function which accepts two numbers and return multiplication

Mult = lambda A, B : A * B 

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   lambda
# //  Input           :   Integer
# //  Output          :   Integer 
# //  Description     :   Accept two number from user and print its multiplication
# //  Date            :   27/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))

    iRet = Mult(No1, No2)

    print("Multiplication is :", iRet)

# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()