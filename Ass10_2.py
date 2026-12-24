def sum_n(n):
    result=0
    for i in range (1,n+1,1):
        result=result+i
    return result

def main():
    n=int(input("Enter a number:"))
    a= sum_n(n)
    print(a)

if __name__=="__main__":
    main()