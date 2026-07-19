# start
valid = 0
low = 0
medium = 0
high = 0
while True:
    rate = int(input("Rate"))
    if rate == -1:
        break
    elif rate > 5 or rate < 0:
        continue
    elif rate == 1 or rate == 2:
        low += 1
        valid += 1
    elif rate == 3:
        medium += 1
        valid += 1
    elif rate == 4 or rate == 5:
        high += 1
        valid += 1
print (valid)
print (low)
print (medium)
print (high)


# stop
