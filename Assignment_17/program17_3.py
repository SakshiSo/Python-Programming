# 3. Write a program which accept one number from user and return its factorial.
# Input: 5    Output: 120

def Fact(No):
    Fact = 1
    
    for i in range(1, No + 1):
        Fact = Fact * i

    return Fact  

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Fact
# //  Input           :   Integer
# //  Output          :   Integer
# //  Description     :   Accept number from user and return its factorial 
# //  Date            :   31/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////  

def main():
    Value = int(input("Enter a number : "))

    Result = Fact(Value)
    print("Factorial is : ", Result)

# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()