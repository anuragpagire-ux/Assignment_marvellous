# Q10. Count of even numbers using filter()

check_even = lambda no: no % 2 == 0

def main():
    data = list(map(int, input("Enter numbers separated by space : ").split()))

    result = len(list(filter(check_even, data)))

    print("Count of even numbers :", result)

if __name__ == "__main__":
    main()
