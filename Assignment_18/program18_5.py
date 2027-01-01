# 5. Write a program which accept N numbers from user and store it into List. Return addition of all
# prime numbers from that list. Main python file accepts N numbers from user and pass each number to 
# ChkPrime() funtion which is part of our user defined module named as MarvellousNum. Name of the 
# function from main python file should be ListPrime().
# Input: Number of elements : 11
# Input: Elements: 13   5   45   7   4   56   10   34   2   5   8
# Output: 54 (13+5+7+2+5)

import MarvellousNum

def ListPrime(No):
    Addition = 0
    for i in range(len(No)):
        if MarvellousNum.ChkPrime(No[i]):
            Addition = Addition + No[i]

    return Addition

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   ListPrime
# //  Input           :   Integer
# //  Output          :   Integer
# //  Description     :   Accept list of number from user and return addition of prime numbers from list
# //  Date            :   1/1/2027
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    N = int(input("Enter number of elements :"))
    List = []

    for i in range(N):
        Value = int(input("Enter elements : "))
        List.append(Value)

    Result = ListPrime(List)

    print("Addition of all prime elements is : ", Result)

# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()