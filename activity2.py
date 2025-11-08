unit = int(input("please input the number of unit"))
if (unit<=50):
    tax = unit*2.60
    sur = 25
elif (unit<=100):
    tax = 130+((unit+50)*3.25)
    sur = 35
elif (unit<=200):
    tax = 130+162.50+((unit - 100)*5.26)
    sur = 45
else:
    tax = 130+162.50+526+((unit - 200)*8.45)
    sur = 75
tot = tax+sur
print("\nElectriciry Bill = %.2f"%tot)


