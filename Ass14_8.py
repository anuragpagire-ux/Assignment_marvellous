# Q8. Addition of two numbers

add = lambda no1, no2: no1 + no2

def main():
    no1 = int(input("Enter first number : "))
    no2 = int(input("Enter second number : "))

    result = add(no1, no2)

    print("Addition :", result)

if __name__ == "__main__":
    main()
