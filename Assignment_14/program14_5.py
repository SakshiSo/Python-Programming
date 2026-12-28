# 4. Write a labda function which accepts one number and return Ture if number is even otherwise False

Even = lambda A : A % 2 == 0 

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   lambda
# //  Input           :   Integer
# //  Output          :   Integer 
# //  Description     :   Accept one number from user and print true is even and false if odd
# //  Date            :   27/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    No = int(input("Enter number :"))

    iRet = Even(No)

    print(iRet)

# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()