# Q1. Square of each number using map()

square = lambda no: no * no

def main():
    data = list(map(int, input("Enter numbers separated by space : ").split()))

    result = list(map(square, data))

    print("List of squares :", result)

if __name__ == "__main__":
    main()
