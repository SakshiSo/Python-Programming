# 4. Write a lambda function which accepts two number and return minimum number.

Minimum = lambda A, B : A if A < B else B

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   lambda
# //  Input           :   Integer
# //  Output          :   Integer 
# //  Description     :   Accept two numbers from user and print the minimum number
# //  Date            :   27/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    No1 = int(input("Enter first number :"))
    No2 = int(input("Enter second number :"))

    iRet = Minimum(No1, No2)

    print("Minimum number is :", iRet)

# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()