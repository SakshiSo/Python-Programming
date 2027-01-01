# 9. Write a program which accept a number from user and return number of digits in that number
# Input: 5187934      Output: 7

def Count(No):
    iCnt = 0
    while No != 0:
        No = No // 10
        iCnt = iCnt + 1

    return iCnt

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Count
# //  Input           :   Integer
# //  Output          :   Integer 
# //  Description     :   Accept number from user and return count of digits in that number
# //  Date            :   31/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    Value = int(input("Enter a number : "))

    Result = Count(Value)
    print("Number of digit is : ", Result)

# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()