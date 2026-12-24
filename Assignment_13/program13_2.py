# 2. Write a program which accepts radius of circle and prints area.

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   AreaOfCircle
# //  Input           :   Integer
# //  Output          :   Integer
# //  Description     :   Print area of circle for user entered length and width
# //  Date            :   24/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def AreaOfCircle(Radius):
    Area = 0
    Area = 3.14 * Radius * Radius

    return Area
    
def main():
    Value = float(input("Enter radius : "))

    Ans = AreaOfCircle(Value)

    print("Area of Circle is : ", Ans)
    
# ///////////////////////////////////////////////////
# //  Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()