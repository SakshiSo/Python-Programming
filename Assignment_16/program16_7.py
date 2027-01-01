# 7. Write a program which contains one function that accept one number from user and returns true 
# if number is divisible by 5 otherwise return false.

# Input: 8        Output: False
# Input: 25       Output: True

def Divisible(No):
    if No % 5 == 0:
        print("True")
    else:
        print("False")

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Divisible
# //  Input           :   Integer
# //  Output          :   True or False 
# //  Description     :   Accept a number from user and display True if number is 
# //                      divisible by 5 otherwise display False
# //  Date            :   30/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    Value = int(input("Enter a number : "))

    Divisible(Value)

# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()