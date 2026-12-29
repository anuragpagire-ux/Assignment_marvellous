# Q9. Multiplication of two numbers

multiply = lambda no1, no2: no1 * no2

def main():
    no1 = int(input("Enter first number : "))
    no2 = int(input("Enter second number : "))

    result = multiply(no1, no2)

    print("Multiplication :", result)

if __name__ == "__main__":
    main()
