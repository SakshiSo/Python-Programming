# 7. Write a lambda function using filter() which accept a list of string and returns a list of strings having length greater than 5

Length = lambda Str : len(Str) > 5

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   lambda
# //  Input           :   List
# //  Output          :   Integer 
# //  Description     :   Accept list of string from user and print list having length greater than 5
# //  Date            :   28/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    Data = list(input("Enter elements : ").split())

    FData = list(filter(Length, Data))

    print("Strings are :", FData)


# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()