unit= 360
if (unit < 50):
    amount = unit*2.60 
    tax= 25
elif (unit <= 100):
    amount= 130+((unit-50)*3.25)
    tax= 35
elif(unit <= 200):
    amount = 130 + 162.50 + ((unit - 100) * 5.26)
    tax = 45

# Check for all the cases other than mentioned

# When units consumed are more than 200

else:
    amount = 130 + 162.50 + 526 + ((unit - 200) * 8.45)
    tax = 75

# Calculate and Display the total electricity bill

# total amount = amount + surcharge

total = amount + tax

print("\nElectricity Bill = %.2f" %total)