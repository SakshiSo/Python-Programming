# 5. Write a program which accept one number from user and check whether number is prime or not
# Input: 5        Output: It is a prome number

def ChkPrime(No):
    iCnt = 0
    for i in range(1, No + 1):
        if No % i == 0:
            iCnt = iCnt + 1

    if iCnt == 2:
        print("It is Prime Number")
    else:
        print("It is not Prime Number")

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   ChkPrime
# //  Input           :   Integer
# //  Output          :   String 
# //  Description     :   Accept number from user and display is it prime or not
# //  Date            :   31/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    Value = int(input("Enter a number : "))

    ChkPrime(Value)

# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()