# 2. Write a program which contains one function named as ChkNum(), which accept one parameter
# as number. If number is even it should display "Even number" otherwise display "Odd number" on console.
#     Input: 11       Output: Odd number
#     Input: 8        Output: Even number 

def ChkNum(No):
    if No % 2 == 0:
        print("Even Number")
    else:
        print("Odd Number")

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   ChkNum
# //  Input           :   Integer
# //  Output          :   String 
# //  Description     :   Accept number from user and check whether it is even or not
# //  Date            :   30/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    Value = int(input("Enter a number : "))

    ChkNum(Value)

# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()