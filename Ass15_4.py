# Q4. Addition of all elements using reduce()

from functools import reduce

add = lambda a, b: a + b

def main():
    data = list(map(int, input("Enter numbers separated by space : ").split()))

    result = reduce(add, data, 0)

    print("Addition :", result)

if __name__ == "__main__":
    main()
