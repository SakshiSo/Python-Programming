# 1. Write a program which accepts one number and checks whether it is prime or not.

# Input: 11
# Output: Prime number

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   ChkPrime
# //  Input           :   Integer
# //  Output          :   String
# //  Description     :   Print whether user entered number is prime or not
# //  Date            :   23/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def ChkPrime(No):
    iCnt = 0

    for i in range(1, No + 1):
        if(No % i == 0):
            iCnt = iCnt + 1

    if(iCnt == 2):
        print("Prime number")
    else:
        print("Not a prime number")

def main():
    Value = int(input("Enter number : "))

    ChkPrime(Value)
    
# ///////////////////////////////////////////////////
# //  Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()