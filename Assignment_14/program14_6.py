# 6. Write a lambda function which accepts one number and return Ture if number is odd otherwise False

Odd = lambda A : A % 2 == 1 

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   lambda
# //  Input           :   Integer
# //  Output          :   Integer 
# //  Description     :   Accept one number from user and print true if odd and false if even
# //  Date            :   27/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    No = int(input("Enter number :"))

    iRet = Odd(No)

    print(iRet)

# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()