# 3. Write a program which accept N numbers from user and store it into List. Return minimum
# number from that list. 
# Input: Number of elements : 4
# Input: Elements : 13   5   45   7
# Output: 5

def Minimum(No):
    iMin = No[0]
    for i in range(len(No)):
        if No[i] < iMin:
            iMin = No[i]

    return iMin

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Minimum
# //  Input           :   Integer
# //  Output          :   Integer
# //  Description     :   Accept list of number from user and return minimum of them
# //  Date            :   1/1/2027
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    N = int(input("Enter number of elements :"))
    List = []

    for i in range(N):
        Value = int(input("Enter elements : "))
        List.append(Value)

    Result = Minimum(List)

    print("Minimum of all elements is : ", Result)

# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()