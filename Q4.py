
def cube(num):
    result=0
    result=num*num*num
    return result

def main():
    no=int(input("Enter number:"))
    ans=cube(no)
    print("Cube of ",no, " is ", ans)


if __name__=="__main__":
    main()