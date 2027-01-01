# 6. Write a program which accept a number from user and check whether that number is positive or negative or zero.
# Input: 11       Output: Positive number
# Input: -8       Output: Negative number
# Input: 0        Output: Zero

def ChkNum(No):
    if No > 0:
        print("Positie number")
    elif No < 0:
        print("Negative number")
    else:
        print("Zero")

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   ChkNum
# //  Input           :   Integer
# //  Output          :   String 
# //  Description     :   Accept number from user and display is it positive or negative or zero
# //  Date            :   30/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    Value = int(input("Enter any number : "))

    ChkNum(Value)

# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()
