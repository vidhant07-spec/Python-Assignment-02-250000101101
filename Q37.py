num = int(input("Enter an integer: "))
if num == 0:
    count = 1
else:
    num = abs(num)
    count = 0
    while num > 0:
        num //= 10
        count += 1

print("Number of digits:", count)
