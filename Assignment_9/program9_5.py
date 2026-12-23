# 5. Write a program which accepts one number and checks whether it is divided by 3 and 5.

# Input: 15
# Output: Divisible by 3 and 5

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Divisible
# //  Input           :   Integer
# //  Output          :   Divisible by 3 and 5 or not
# //  Description     :   Print divisibility of user entered number
# //  Date            :   23/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def Divisible(No):
    if((No % 3 == 0) and (No % 5 == 0)):
        print("Divisible by 3 and 5")
    else:
        print("Not Divisible by 3 and 5")


def main():
    Value = int(input("Enter number : "))

    Divisible(Value)
    
# ///////////////////////////////////////////////////
# //  Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()