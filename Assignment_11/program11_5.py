# 3. Write a program which accepts one number and checks whether it is palindrome or not.

# Input: 121
# Output: Palindrome

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Palindrome
# //  Input           :   Integer
# //  Output          :   String 
# //  Description     :   Print whether user entered number is palindrome or not
# //  Date            :   23/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def Palindrome(No):
    Original = No
    iRev = 0

    while(No != 0):
        iDigit = No % 10
        iRev = (iRev * 10) + iDigit
        No = No // 10 

    if(Original == iRev):
        print("Palindrome") 
    else:
        print("Not a palindrome") 

def main():
    Value = int(input("Enter number : "))

    Palindrome(Value)
    
# ///////////////////////////////////////////////////
# //  Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()