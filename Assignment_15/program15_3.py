# 3. Write a lambda function using filter() which accept a list of numbers and returns a list of odd number

Odd = lambda no : no % 2 == 1

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   lambda
# //  Input           :   List
# //  Output          :   Integer 
# //  Description     :   Accept list of numbers from user and print a list of odd element from list
# //  Date            :   28/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    Data = list(map(int,input("Enter elements : ").split()))

    FData = list(filter(Odd, Data))

    print("Odd element in List are : ", FData)


# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()