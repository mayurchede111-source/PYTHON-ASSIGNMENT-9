def chkDivisible(a):
    Result = a % 3 ==0 and a % 5 == 0
    return Result
def main():
    value = int(input("Enter a Number : "))

    Ans = chkDivisible(value)

    if (Ans):
        print("It is divisible by 3 & 5")
    else:
        print("It is not divisible by 3 & 5")

if __name__ == "__main__":
    main()