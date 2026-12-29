# Q6. Minimum element using reduce()

from functools import reduce

minimum = lambda a, b: a if a < b else b

def main():
    data = list(map(int, input("Enter numbers separated by space : ").split()))

    result = reduce(minimum, data)

    print("Minimum element :", result)

if __name__ == "__main__":
    main()
