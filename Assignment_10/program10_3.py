# 3. Write a program which accepts one number and prints factorial of that number.

# Input: 5
# Output: 120

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Fact
# //  Input           :   Integer
# //  Output          :   Integer 
# //  Description     :   Print Factorial of user entered number
# //  Date            :   23/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def Fact(No):
    Fact = 1

    for i in range(1, No + 1):
        Fact = Fact * i

    return Fact
        

def main():
    Value = int(input("Enter number : "))

    Ans = Fact(Value)

    print(Ans)
    
# ///////////////////////////////////////////////////
# //  Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()