# def chkGreater():
#     No1 = int(input("Enter first Number:"))
#     No2 = int(input("Enter second Number:"))

#     if (No1>No2):
#         print("greater No. is:",No1)
#     else:
#         print("Greater No. is :",No2)

# if __name__ == "__main__":
#     chkGreater()



def chkGreater(No1,No2):
    if (No1>No2):
        return No1
    else:
        return No2

def main():
    No1 = int(input("Enter first Number:"))
    No2 = int(input("Enter second Number:"))

    Result = chkGreater(No1,No2)

    print("Greater No. is:",Result)

if __name__ == "__main__":
    main()

    