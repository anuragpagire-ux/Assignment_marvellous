# Q5. Maximum element using reduce()

from functools import reduce

maximum = lambda a, b: a if a > b else b

def main():
    data = list(map(int, input("Enter numbers separated by space : ").split()))

    result = reduce(maximum, data)

    print("Maximum element :", result)

if __name__ == "__main__":
    main()
