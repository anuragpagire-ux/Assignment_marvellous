# Q8. Numbers divisible by both 3 and 5 using filter()

divisible = lambda no: no % 3 == 0 and no % 5 == 0

def main():
    data = list(map(int, input("Enter numbers separated by space : ").split()))

    result = list(filter(divisible, data))

    print("Numbers divisible by 3 and 5 :", result)

if __name__ == "__main__":
    main()
