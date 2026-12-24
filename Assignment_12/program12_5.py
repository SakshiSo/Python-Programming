# 3. Write a program which accepts one number and prints that many numbers in reverse order.

# Input: 5
# Output: 5  4  3  2  1

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Rev
# //  Input           :   Integer
# //  Output          :   Integer 
# //  Description     :   Print Reverse series of user entered number
# //  Date            :   24/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def Rev(No):

    for i in range(No, 0, -1):
        print(i, end = " ")

def main():
    Value = int(input("Enter number : "))

    Rev(Value)
    
# ///////////////////////////////////////////////////
# //  Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()