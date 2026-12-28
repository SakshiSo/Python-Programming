# 10. Write a lambda function which accepts three numbers and return largest number

Largest = lambda A, B, C : A if A > B and A > C else B if B > C else C

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   lambda
# //  Input           :   Integer
# //  Output          :   Integer 
# //  Description     :   Accept three numbers from user and print largest of them
# //  Date            :   27/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    No1 = int(input("Enter first number : "))
    No2 = int(input("Enter second number : "))
    No3 = int(input("Enter second number : "))

    iRet = Largest(No1, No2, No3)

    print("Largest number is :", iRet)

# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()