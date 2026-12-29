# Q5. True if number is even otherwise False

check_even = lambda no: no % 2 == 0

def main():
    no = int(input("Enter number : "))

    result = check_even(no)

    print("Is number even :", result)

if __name__ == "__main__":
    main()
