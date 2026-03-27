numbers = [10, 20, 30, 40, 50]
search = 30

for num in numbers:
    if num == search:
        print("Number found:", num)
        break
else:
    print("Number not found")
