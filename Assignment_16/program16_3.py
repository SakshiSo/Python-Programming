# 3. Write a function which contains one function named as Add() which accepts two numbers from user
# and return addition of that two numbers.
# Input : 11 5        Output: 16

def Add(No1, No2):
    Ans = 0
    Ans = No1 + No2

    return Ans

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Add
# //  Input           :   Integer, Integer
# //  Output          :   Integer 
# //  Description     :   Accept two numbers from user and return addition
# //  Date            :   30/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    iRet = 0

    iRet = Add(Value1, Value2)
    print("Addition is : ", iRet)

# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()
