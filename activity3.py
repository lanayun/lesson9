select = int(input("what do you want to ride? 1.bike 2.car:"))
if select == 1:
    set = "bike"
    bselect = int(input("1.scooty 2. normal:"))
    if bselect == 1:
        set2 ="scooty"
    else:
        set2 = "normal"
elif select == 2:
    set = "car"
    bselect = int(input("1.fast 2.normal"))
    if bselect == 1:
        set2 = "fast"
    else:
        set2 = "normal"
print(F"the select is {set2 +" "+ set}")