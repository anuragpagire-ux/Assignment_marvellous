# Q2. Cube of a number

cube = lambda no: no * no * no

def main():
    no = int(input("Enter number : "))

    result = cube(no)

    print("Cube :", result)

if __name__ == "__main__":
    main()
