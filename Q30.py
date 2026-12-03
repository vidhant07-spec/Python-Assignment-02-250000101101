units = float(input("Enter the total electricity units consumed: "))
bill = 0.0
if units <= 100:
    bill = units * 3.00
else:
    if units <= 200:
        bill = (100 * 3.00) + ((units - 100) * 4.50)
    else:
        if units <= 300:
            bill = (100 * 3.00) + (100 * 4.50) + ((units - 200) * 6.00)
        else:
            bill = (100 * 3.00) + (100 * 4.50) + (100 * 6.00) + ((units - 300) * 7.50)

print("Total bill is",bill)
