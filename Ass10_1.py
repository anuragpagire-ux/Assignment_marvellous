

def table(n):
    for i in range(1, 11):
        print( i,"*", n,"=", i*n)

def main():
    a=int(input("Enter a number: "))
    table(a)

if __name__ == "__main__":
    main()
    