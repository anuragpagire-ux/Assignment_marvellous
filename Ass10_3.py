def factorial(n):
    result=1
    for i in range (1,n+1):
        result=result*i
    return result

def main():
    n=int(input("Enter a number:"))
    a= factorial(n)
    print(a)

if __name__=="__main__":
    main()