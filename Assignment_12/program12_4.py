# 3. Write a program which accepts one number and prints that many numbers starting from 1.

# Input: 5
# Output: 1  2  3  4  5

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Series
# //  Input           :   Integer
# //  Output          :   Integer 
# //  Description     :   Print series of user entered number
# //  Date            :   24/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def Series(No):

    for i in range(1, No + 1):
        print(i, end = " ")

def main():
    Value = int(input("Enter number : "))

    Series(Value)
    
# ///////////////////////////////////////////////////
# //  Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()