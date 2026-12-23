# 3. Write a program which accepts one number and prints sum of digits.

# Input: 123
# Output: 6

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Sum
# //  Input           :   Integer
# //  Output          :   Integer 
# //  Description     :   Print sum of all digits of user entered number
# //  Date            :   23/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def Sum(No):
    Sum = 0

    while(No != 0):
        iDigit = No % 10
        Sum = Sum + iDigit
        No = No // 10

    return Sum
        

def main():
    Value = int(input("Enter number : "))

    Ans = Sum(Value)

    print(Ans)
    
# ///////////////////////////////////////////////////
# //  Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()