# 2. Write a program which accept N numbers from user and store it into list. Return Maximum 
# number from that list
# Input: Number of elements: 7
# Input: Elements : 13   5   45   7   4    56   34
# Output: Maximum number is : 56

def Maximum(No):
    iMax = No[0]
    for i in range(len(No)):
        if No[i] > iMax:
            iMax = No[i]

    return iMax

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Maximum
# //  Input           :   Integer
# //  Output          :   Integer
# //  Description     :   Accept number from user and return maximum number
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

    Result = Maximum(List)

    print("Maxinum of all elements is : ", Result)

# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()