Reason=input("Did you have any medical cause: ")
if Reason=="yes":
    print("You are eligible for the exam")
elif Reason=="no":
    attendance=int(input("What is your attendance percentage: "))
    if attendance>75:
        print("You are eligible for the exam")
        print("Allowed")
    else:
        print("You are not eligible for the exam")
        print("Denied")
else:
    print("Invalid input")