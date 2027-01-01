# 5. Write a program which display 10 to 1 on screen.
# Output: 10  9   8   7   6   5   4   3   2   1

def Display():
    for i in range(10, 0, -1):
        print(i, end="\t")

# ///////////////////////////////////////////////////
# //
# //  Function Name   :   Display
# //  Input           :   -
# //  Output          :   Integer 
# //  Description     :   Display 10 to 1 on screen
# //  Date            :   30/12/2026
# //  Author          :   Sakshi Avinash Sonavane
# //
# ///////////////////////////////////////////////////

def main():
    Display()

# ///////////////////////////////////////////////////
# // Entry point of the application
# ///////////////////////////////////////////////////

if __name__ == "__main__":
    main()