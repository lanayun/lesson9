point = int(input("please enter your points:"))
med = input("do you have a medical list?(Y/N):")

if med == "N":
    if point <75:
        print("sorry you are not allowed")
    else:
        print("you are allowed")


else:
    print("you are allowed")