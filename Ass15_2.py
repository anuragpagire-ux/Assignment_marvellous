# Q2. Even numbers using filter()

check_even = lambda no: no % 2 == 0

def main():
    data = list(map(int, input("Enter numbers separated by space : ").split()))

    result = list(filter(check_even, data))

    print("Even numbers :", result)

if __name__ == "__main__":
    main()
