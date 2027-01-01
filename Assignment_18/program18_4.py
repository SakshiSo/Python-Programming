# 4. Write a program which accept N  umbers from user and store it into List. Accept one another
# number from usser and return frequency  of that number from list.
# Input: Elements : 13   5   45   7   4    56   34    2   5   65
# Element to search: 5
# Output: 3

def Frequency(No, Num):
    Count = 0
    for i in range(len(No)):
        if No[i] == Num:
            Count = Count + 1
    return Count

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Frequency
# //  Input           :   Integer
# //  Output          :   Integer
# //  Description     :   Accept list of number from user and return frequency of the specified number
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

    Ele = int(input("Enter the element you want to search : "))

    Result = Frequency(List, Ele)

    print("Frequency of the element is : ", Result)

# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()