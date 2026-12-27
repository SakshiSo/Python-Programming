# 4. Write a labda function which accepts one number and return Ture if number is even otherwise False

Even = lambda A : A % 2 == 0 

def main():
    No = int(input("Enter number :"))

    iRet = Even(No)

    print(iRet)

if __name__ == "__main__":
    main()