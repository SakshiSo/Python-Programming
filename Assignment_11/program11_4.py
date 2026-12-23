# 3. Write a program which accepts one number and prints reverse of that number.

# Input: 123
# Output: 321

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Rev
# //  Input           :   Integer
# //  Output          :   Integer 
# //  Description     :   Print Reverese of user entered number
# //  Date            :   23/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def Rev(No):
    iRev = 0

    while(No != 0):
        iDigit = No % 10
        iRev = (iRev * 10) + iDigit
        No = No // 10

    return iRev

def main():
    Value = int(input("Enter number : "))

    Ans = Rev(Value)

    print(Ans)
    
# ///////////////////////////////////////////////////
# //  Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()