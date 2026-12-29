# Q7. True if number is divisible by 5

divisible = lambda no: no % 5 == 0

def main():
    no = int(input("Enter number : "))

    result = divisible(no)

    print("Is number divisible by 5 :", result)

if __name__ == "__main__":
    main()
