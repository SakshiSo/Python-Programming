# 3. Write a program which accepts two numbers and prints addition, subtraction, multiplication and division.

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Add, Sub, Mult, Div
# //  Input           :   Integer
# //  Output          :   Integer 
# //  Description     :   Print Addition, subtraction, multiplication and division of user entered number
# //  Date            :   24/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def Sum(No1, No2):
    Sum = 0
    Sum = No1 + No2

    return Sum

def Sub(No1, No2):
    Sub = 0
    Sub = No1 - No2

    return Sub

def Mult(No1, No2):
    Mult = 0
    Mult = No1 * No2

    return Mult

def Div(No1, No2):
    Div = 0
    Div = No1 / No2

    return Div
        

def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Ans = Sum(Value1, Value2)
    print("Addition is :", Ans)

    Ans = Sub(Value1, Value2)
    print("Subtraction is : ", Ans)

    Ans = Mult(Value1, Value2)
    print("Multiplication is : ", Ans)

    Ans = Div(Value1, Value2)
    print("Division is : ", Ans)
    
# ///////////////////////////////////////////////////
# //  Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()