# 1. Create a module named as Arithmetic which contains 4 functions as Add() for Addition, 
# Sub() for Subtraction, Mult() for multiplication and Div() for division. All functions 
# accepts two parameters as number and perform the operation. Write a python program which call 
# all the functions from Arithmetic module by accepting the parameters from user.

import Arithmetic

def main():
    Value1 = int(input("Enter first number : "))
    Value2 = int(input("Enter second number : "))

    Arithmetic.Add(Value1, Value2)
    Arithmetic.Sub(Value1, Value2)
    Arithmetic.Mult(Value1, Value2)
    Arithmetic.Div(Value1, Value2)

# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()