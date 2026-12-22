
def ChkDivisible(num):
    if(num % 3==0 & num% 5 ==0 ):
        return True
    else:
        return False

def main():
    no=int(input("Enter number :"))
    if(ChkDivisible(no)):
        print(no, "is Divisible by 3 and 5")
        

if __name__=="__main__":
    main()