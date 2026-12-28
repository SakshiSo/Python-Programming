# 2. Write a lambda function which accepts one number and return cube of that number.

Cube = lambda No : No ** 3

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   lambda
# //  Input           :   Integer
# //  Output          :   Integer 
# //  Description     :   Print Reverse series of user entered number
# //  Date            :   27/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    value = int(input("Enter number : "))

    iRet = Cube(value)

    print("Cube is : ", iRet)

# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()