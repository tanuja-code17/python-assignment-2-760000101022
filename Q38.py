n = int(input("Enter a number: "))

total = 0
while n > 0:
    rem = n % 10
    total += rem
    n = n // 10

print("Sum of digits:", total)
