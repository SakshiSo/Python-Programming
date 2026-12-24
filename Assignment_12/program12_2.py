# 2. Write a program which accepts two number and prints its factors.

# Input: 12
# Output: 1  2  3  4   6  12

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Factor
# //  Input           :   Integer
# //  Output          :   Integer 
# //  Description     :   Print Factors of user entered number
# //  Date            :   24/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def Factor(No):
    for i in range(1, No+1):
        if(No % i == 0):
            print(i, end=" ")     

def main():
    Value = int(input("Enter number : "))

    Factor(Value)
    
# ///////////////////////////////////////////////////
# //  Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()