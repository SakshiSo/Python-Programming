# 4. Write a lambda function which accepts two number and return minimum number.

Minimum = lambda A, B : A if A < B else B

def main():
    No1 = int(input("Enter first number :"))
    No2 = int(input("Enter second number :"))

    iRet = Minimum(No1, No2)

    print("Minimum number is :", iRet)

if __name__ == "__main__":
    main()