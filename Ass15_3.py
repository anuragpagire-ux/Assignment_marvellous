# Q3. Odd numbers using filter()

check_odd = lambda no: no % 2 != 0

def main():
    data = list(map(int, input("Enter numbers separated by space : ").split()))

    result = list(filter(check_odd, data))

    print("Odd numbers :", result)

if __name__ == "__main__":
    main()
