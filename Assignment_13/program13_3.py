# 3. Write a program which accepts one number and checks whether it is perfect number or not.

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   ChkPerfect
# //  Input           :   Integer
# //  Output          :   Integer 
# //  Description     :   Print whether user entered number is perfect or not
# //  Date            :   24/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def ChkPerfect(No):
    Sum = 0

    for i in range(1, No):
        if(No % i == 0):
            Sum = Sum + i

    if(Sum == No):
        print("Perfect number")
    else:
        print("Not a perfect number")

def main():
    Value = int(input("Enter number : "))

    ChkPerfect(Value)
    
# ///////////////////////////////////////////////////
# //  Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()