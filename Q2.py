def ChkGrater(num1, num2):
    print("Entered numbers :",num1,num2)
    if num1>num2 :
        print(num1,"is grater number",)
    else:
        print(num2,"is grater number")


def main():
    no1=int(input("Enter first number:"))
    no2=int(input("Enter second number :"))
    ChkGrater(no1,no2)
  


if __name__=="__main__":
    main()