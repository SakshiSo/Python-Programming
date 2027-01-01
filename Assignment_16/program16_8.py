# 8. Write a program which accept number from user and print that number of "*" on screen
# Input : 5       Output: *   *   *   *   *

def Display(No):
    for No in range(No):
        print("*", end = "\t")

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Display
# //  Input           :   Integer
# //  Output          :   * 
# //  Description     :   Accept a number from user and display that number of * on screen
# //  Date            :   30/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    Value = int(input("Enter a number : "))

    Display(Value)

# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()