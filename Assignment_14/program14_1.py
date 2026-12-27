# 1. Write a lambda function which accepts one number and returns square of that number.

Square = lambda No : No * No

def main():
    value = int(input("Enter number : "))

    iRet = Square(value)

    print("Square is :", iRet)

if __name__ == "__main__":
    main()