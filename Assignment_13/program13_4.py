# 4. Write a program which accepts one number and prints binary equivalent.

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Binary
# //  Input           :   Integer
# //  Output          :   Integer 
# //  Description     :   Print binary of user entered number
# //  Date            :   24/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def Binary(No):
    Result = ""

    while(No > 0):
        Digit = No % 2
        Result = str(Digit) + Result
        No = No // 2

    print("Binary equivalent :", Result)

def main():
    Value = int(input("Enter number : "))

    Binary(Value)
    
# ///////////////////////////////////////////////////
# //  Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()