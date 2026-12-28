# 2. Write a lambda function using filter() which accept a list of numbers and returns a list of even number

Even = lambda no : no % 2 == 0

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   lambda
# //  Input           :   List
# //  Output          :   Integer 
# //  Description     :   Accept list of numbers from user and print a list of even element from list
# //  Date            :   28/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    Data = list(map(int,input("Enter elements : ").split()))

    FData = list(filter(Even, Data))

    print("Even element in List are : ", FData)


# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()