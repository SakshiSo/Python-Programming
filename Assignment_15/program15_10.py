# 10. Write a lambda function using filter() which accept a list of numbers and returns the count of even numbers

CountEven = lambda no : no % 2 == 0

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   lambda
# //  Input           :   List
# //  Output          :   Integer 
# //  Description     :   Accept list of numbers from user and return count of even elements
# //  Date            :   28/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    Data = list(map(int, input("Enter elements : ").split()))

    Count = len(list(filter(CountEven, Data)))

    print("Count of even elements in list is :", Count)


# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()