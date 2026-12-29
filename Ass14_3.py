# Q3. Maximum of two numbers

maximum = lambda no1, no2: no1 if no1 > no2 else no2

def main():
    no1 = int(input("Enter first number : "))
    no2 = int(input("Enter second number : "))

    result = maximum(no1, no2)

    print("Maximum number :", result)

if __name__ == "__main__":
    main()
