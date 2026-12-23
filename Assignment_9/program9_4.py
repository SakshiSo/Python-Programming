# 4. Write a program which accepts one number and prints cube of that number.

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Cube
# //  Input           :   Integer
# //  Output          :   Integer
# //  Description     :   Print cube of user entered number
# //  Date            :   23/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def Cube(No):
    Result = 0
    Result = No * No * No

    return Result

def main():
    Value = int(input("Enter number : "))

    Ans = Cube(Value)
    print(Ans)

# ///////////////////////////////////////////////////
# //  Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()