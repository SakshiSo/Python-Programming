# 3. Write a lambda function which accepts two numbers and return maximum number.

Maximum = lambda A,B : A if A > B else B

def main():
    No1 = int(input("Enter first number :"))
    No2 = int(input("Enter second number :"))

    iRet = Maximum(No1, No2)
    print("Maximum number is :",iRet)

if __name__ == "__main__":
    main()