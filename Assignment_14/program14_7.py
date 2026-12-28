# 7. Write a lambda function which accepts one number and return Ture if divisible by 5

Divide = lambda A : A % 5 == 0 

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   lambda
# //  Input           :   Integer
# //  Output          :   Integer 
# //  Description     :   Accept one number from user and print true if divisible by 5
# //  Date            :   27/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    No = int(input("Enter number :"))

    iRet = Divide(No)

    print(iRet)

# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()