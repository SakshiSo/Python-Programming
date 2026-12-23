# 2. Write a program which accepts one number and prints sum of first N natural numbers.

# Input: 5
# Output: 15

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Sum
# //  Input           :   Integer
# //  Output          :   Integer 
# //  Description     :   Print Sum of user entered number
# //  Date            :   23/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def Sum(No):
    Sum = 0

    for i in range(1, No + 1):
        Sum = Sum + i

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