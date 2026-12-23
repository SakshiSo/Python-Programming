# 2. Write a program which contains one function ChkGreater() that accepts two numbers and prints the greater number.
 
# Input: 10  20
# Output: 20 is Greater

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   ChkGreater
# //  Input           :   Integer, Integer
# //  Output          :   Integer
# //  Description     :   Print Greater number
# //  Date            :   23/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def ChkGreater(No1, No2):

    if(No1 > No2):
        print(No1, "is Greater")
    else:
        print(No2, "is Greater")



def main():
    Value1 = int(input("Enter 1st number : "))
    Value2 = int(input("Enter 2nd number : "))

    ChkGreater(Value1, Value2)

# ///////////////////////////////////////////////////
# //  Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()