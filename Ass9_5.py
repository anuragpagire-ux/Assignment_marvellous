def divide(n):
    if n%3==0 and n%5==0:
        print("Divisible by both 3 and 5")
    else:
        print(" NOT Divisible by both 3 and 5",n)

def main():
    a=int(input("enter a number:"))
    divide(a)
if __name__=="__main__":
    main()