# 1. Write a program which accept N numbers from user and store it into list. Return addition
# of all elements from the list. 
# Input: Number of elements: 6
# Input Elements: 13   5   45   7   4    56
# Output: 130

def Add(No):
    Addition = 0
    for i in range(len(No)):
        Addition = Addition + No[i]

    return Addition

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Add
# //  Input           :   Integer
# //  Output          :   Integer
# //  Description     :   Accept number from user and return addition of all elements
# //  Date            :   1/01/2027
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    N = int(input("Enter number of elements :"))
    List = []

    for i in range(N):
        Value = int(input("Enter elements : "))
        List.append(Value)

    Result = Add(List)

    print("Addition of all elements is : ", Result)

# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()