units=int(input("Please enter the no. if units consumed by you:"))
if units<50:
    amount=units*2.60
    surcharge=25
elif units<=100:
    amount=130+((units-50)*3.25)
    surcharge=35
elif units<=200:
    amount=130+162.50+((units-100)*5.25)
    surcharge=75
else:
    amount=130+162.50+525+((units-200)*8.45)
    surcharge=75
total=amount+surcharge
print("\nElectricity bill=%.2f" %total)