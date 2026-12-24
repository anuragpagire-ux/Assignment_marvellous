
def checkgrster(a,b):
    if a>b:
        print (a,"is grater")
    else:
        print(b,"is grater")


def main():
    a=int(input("enter first number:"))
    b=int(input("enter second number:"))
    checkgrster(a,b)

if __name__=="__main__":
    main()