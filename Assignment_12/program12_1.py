# 1. Write a program which accepts one character and checks whether it is vowel or consonant.

# Input: a
# Output: Vowel

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   ChkVowel
# //  Input           :   Integer
# //  Output          :   String
# //  Description     :   Print whether user entered number is prime or not
# //  Date            :   24/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def ChkVowel(ch):

    if(ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u' or
        ch == 'A' or ch == 'E' or ch == 'I' or ch == 'O' or ch == 'U'):
        print("Vowel")
    else:
        print("Consonant")

def main():
    Value = input("Enter character : ")

    ChkVowel(Value)
    
# ///////////////////////////////////////////////////
# //  Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()