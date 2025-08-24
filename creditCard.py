# python credit card validator program used by major payment gteways.
# my intention is to practice the syntax and writing code.

# how program works?
# 1) Remove any '-' or ' ' space or hyphen
# 2) add all digits in odd places from right to left 
# 3) double every second digit from right to left. If result is 2-digit number, add the digits of the number to get single digit
# 4) sum the totals of steps 2 and 3 
# 5) to check if credit card is valid - see if the total is divisible by 10. If it is - card is valid. If not card is invalid

sumOddDigits = 0
sumEvenDigits = 0
total = 0

# step 1 - accept a user input
cardNumber = input("Enter credit card number: ") # we are keeping input as string for now
cardNumber = cardNumber.replace("-", "")
cardNumber = cardNumber.replace(" ", "")
cardNumber = cardNumber[::-1]

#step 2
for x in cardNumber[::2]:
    # sumOddDigits = sumOddDigits + x
    # or
    sumOddDigits += int(x)

# step 3
for x in cardNumber[1::2]:
    x = int(x * 2)
    if x >= 10:
        sumEvenDigits += (1 + (x % 10))
    else:
        sumEvenDigits += x

# step 4
total = sumEvenDigits + sumOddDigits

# step 5
if total % 10 == 0:
    print("card is valid")
else:
    print("card is invalid")
    