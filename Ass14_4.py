# Q4. Minimum of two numbers

minimum = lambda no1, no2: no1 if no1 < no2 else no2

def main():
    no1 = int(input("Enter first number : "))
    no2 = int(input("Enter second number : "))

    result = minimum(no1, no2)

    print("Minimum number :", result)

if __name__ == "__main__":
    main()
