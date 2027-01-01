# 7. Write a program which accept one number and display below pattern
# Input: 5
# Output: 1   2   3   4   5
#         1   2   3   4   5
#         1   2   3   4   5
#         1   2   3   4   5
#         1   2   3   4   5

def Display(No):
    for i in range(1, No + 1):
        for j in range(1, No + 1):
            print(j, end = "\t")
        print()

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Display
# //  Input           :   Integer
# //  Output          :   Integer pattern
# //  Description     :   Accept number from user and display pattern on screen 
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