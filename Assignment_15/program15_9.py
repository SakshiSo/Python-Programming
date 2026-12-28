# 9. Write a lambda function using reduce() which accept a list of numbers and returns a the product of all elements
from functools import reduce

Product = lambda no1, no2 : no1 * no2

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   lambda
# //  Input           :   List
# //  Output          :   Integer 
# //  Description     :   Accept list of numbers from user and return product of all elements
# //  Date            :   28/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    Data = list(map(int, input("Enter elements : ").split()))

    FData = reduce(Product, Data)

    print("Product is :", FData)


# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()