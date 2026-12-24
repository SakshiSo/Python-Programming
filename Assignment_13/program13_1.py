# 1. Write a program which accepts length and width of rectangle and prints area.

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   AreaOfRect
# //  Input           :   Integer
# //  Output          :   Integer
# //  Description     :   Print area of rectangle for user entered length and width
# //  Date            :   24/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def AreaOfRect(No1, No2):
    Area = 0
    Area = No1 * No2

    return Area
    
def main():
    Value1 = int(input("Enter length : "))
    Value2 = int(input("Enter width : "))

    Ans = AreaOfRect(Value1, Value2)

    print("Area of Rectangle is : ", Ans)
    
# ///////////////////////////////////////////////////
# //  Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()