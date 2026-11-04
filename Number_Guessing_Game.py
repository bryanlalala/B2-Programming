import random

#prints a random integer between 1 & 100

x = random.randint(1,100)

#print(x)
count = 0
keep_going = "yes"

while keep_going == "yes":
    number = int(input("Enter a number: "))
    count += 1
    if number > x:
        print("To High, Try Again!")
    if number < x:
        print("To Low, Try Again!")
    if number == x:
        print("That's Correct!. Total Numbers of attempt taken to guess correctly:", count)
        keep_going = "no"

