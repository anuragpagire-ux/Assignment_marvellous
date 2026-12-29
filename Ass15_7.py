# Q7. Strings having length greater than 5 using filter()

check_length = lambda word: len(word) > 5

def main():
    data = input("Enter strings separated by space : ").split()

    result = list(filter(check_length, data))

    print("Strings with length greater than 5 :", result)

if __name__ == "__main__":
    main()
