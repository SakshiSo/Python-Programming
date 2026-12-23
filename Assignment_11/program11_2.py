# 2. Write a program which accepts one number and prints counts of digits in that numbers.

# Input: 7521
# Output: 4

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Count
# //  Input           :   Integer
# //  Output          :   Integer 
# //  Description     :   Print Count of user entered number
# //  Date            :   23/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def Count(No):
    iCnt = 0

    while(No != 0):
        iDigit = No % 10
        iCnt = iCnt + 1
        No = No // 10

    return iCnt
        

def main():
    Value = int(input("Enter number : "))

    Ans = Count(Value)

    print(Ans)
    
# ///////////////////////////////////////////////////
# //  Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()