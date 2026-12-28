# 6. Write a lambda function using reduce() which accept a list of numbers and returns minimum element
from functools import reduce 

Min = lambda A, B : A if A < B else B

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   lambda
# //  Input           :   List
# //  Output          :   Integer 
# //  Description     :   Accept list of numbers from user and print minimum element
# //  Date            :   28/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    Data = list(map(int,input("Enter elements : ").split()))

    FData = reduce(Min, Data)

    print("Minimum element in List is : ", FData)


# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()