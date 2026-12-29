# Q6. True if number is odd otherwise False

check_odd = lambda no: no % 2 != 0

def main():
    no = int(input("Enter number : "))

    result = check_odd(no)

    print("Is number odd :", result)

if __name__ == "__main__":
    main()
