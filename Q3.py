def square(a):
    Result = a*a
    return Result

def main():
    value = int(input("Enter a Number:"))

    Result = square(value)

    print ("Square is:",Result)

if __name__ == "__main__":
    main()