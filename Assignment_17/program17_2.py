# 2. Write a program which accept one number and display below pattern.
# Input: 5
# Output: *   *   *   *   *
#         *   *   *   *   *
#         *   *   *   *   *
#         *   *   *   *   *
#         *   *   *   *   *

def Display(No):
    for i in range(No):        
        for j in range(No):
            print("*", end = "\t")
        print()

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Display
# //  Input           :   Integer
# //  Output          :   * 
# //  Description     :   Accept number from user and display * on screen in pattern
# //  Date            :   31/12/2026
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