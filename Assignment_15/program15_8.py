# 8. Write a lambda function using filter() which accept a list of numbers and returns a list of numbers divisible by both 3 and 5

Divisible = lambda no : no % 3 == 0 and no % 5 == 0

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   lambda
# //  Input           :   List
# //  Output          :   Integer 
# //  Description     :   Accept list of numbers from user and list of elements divisible by 3 and 5
# //  Date            :   28/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    Data = list(map(int, input("Enter elements : ").split()))

    FData = list(filter(Divisible, Data))

    print("Numbers divisible by 3 and 5 are :", FData)


# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()