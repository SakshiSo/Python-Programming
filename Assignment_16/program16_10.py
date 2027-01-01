# 10. Write a progarm which accept name from user and display length of its name.
# Input : Marvellous      Output: 10

def Length(Str):
    iCnt = 0

    for i in Str:
        iCnt = iCnt + 1

    print("Length is :", iCnt)

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Length
# //  Input           :   String
# //  Output          :   Integer 
# //  Description     :   Accept String from user and return length of that string
# //  Date            :   30/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    Name = input("Enter any name : ")

    Length(Name)

# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()
