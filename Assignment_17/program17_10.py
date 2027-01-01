# 10. Write a program which accept number from user and return addition of digits in that number
# Input: 5187934      Output: 37

def AddDigit(No):
    iSum = 0

    while No != 0:
        iDigit = No % 10
        iSum = iSum + iDigit
        No = No // 10

    return iSum

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   AddDigit
# //  Input           :   Integer
# //  Output          :   Integer 
# //  Description     :   Accept number from user and display its sum of digits
# //  Date            :   31/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    Value = int(input("Enter a number : "))

    Result = AddDigit(Value)

    print("Addition of digits is : ", Result)

# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()