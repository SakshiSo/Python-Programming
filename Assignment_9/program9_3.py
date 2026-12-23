# 3. Write a program which accepts one number and prints square of that number.

# Input: 5
# Output: 25

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Square
# //  Input           :   Integer
# //  Output          :   Integer
# //  Description     :   Print square of user entered number
# //  Date            :   23/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def Square(No):
    Result = 0
    Result = No * No

    return Result

def main():
    Value = int(input("Enter number : "))

    Ans = Square(Value)
    print(Ans)

# ///////////////////////////////////////////////////
# //  Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()