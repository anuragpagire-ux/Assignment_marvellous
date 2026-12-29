# Q9. Product of all elements using reduce()

from functools import reduce

product = lambda a, b: a * b

def main():
    data = list(map(int, input("Enter numbers separated by space : ").split()))

    result = reduce(product, data, 1)

    print("Product :", result)

if __name__ == "__main__":
    main()
