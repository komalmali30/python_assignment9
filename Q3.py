def squre(num):
    result=0
    result=num*num
    return result

def main():
    no=int(input("Enter number:"))
    ans=squre(no)
    print("squre of ",no, "is =", ans)


if __name__=="__main__":
    main()