# 4. Write a program which accept one number from user and return addition of its factors.
# Input: 12       Output: 16  (1+2+3+4+6)

def Factors(No):
    FactAdd = 0
    for i in range(1, No, 1):
        if No % i == 0:
            FactAdd = FactAdd + i

    return FactAdd

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Factors
# //  Input           :   Integer
# //  Output          :   Integer 
# //  Description     :   Accept number from user and display addition of its factors
# //  Date            :   31/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    Value = int(input("Enter a number : "))

    Result = Factors(Value)

    print("Addition of factors is : ", Result)

# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()