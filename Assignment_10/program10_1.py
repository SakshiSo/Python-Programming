# 1. Write a program which accepts one number and prints multiplication table of that number.

# Input: 4
# Output: 4  8  12  16  20  24  28  32  36  40

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Table
# //  Input           :   Integer
# //  Output          :   Integer series
# //  Description     :   Print table of user entered number
# //  Date            :   23/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def Table(No):
    for i in range(1, 11, 1):
        print(No*i, end="\t")

def main():
    Value = int(input("Enter number : "))

    Table(Value)
    
# ///////////////////////////////////////////////////
# //  Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()