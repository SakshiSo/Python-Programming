# 2. Write a lambda function which accepts one number and return cube of that number.

Cube = lambda No : No ** 3

def main():
    value = int(input("Enter number : "))

    iRet = Cube(value)

    print("Cube is : ", iRet)

if __name__ == "__main__":
    main()