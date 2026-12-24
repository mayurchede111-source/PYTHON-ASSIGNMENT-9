def cube(a):
    Result = a*a*a
    return Result

def main():
    value = int(input("Enter a Number:"))

    Result = cube(value)

    print ("cube  is:",Result)

if __name__ == "__main__":
    main()