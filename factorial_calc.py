
again = "yes"

while again == "yes":
    num = int(input("Enter a non negative whole number: "))

    if num == 0:
        print("0! = 1")
    else:
        total = 1
        print(num, "! =")

        for i in range(num, 0, -1):
            total = total * i
            print(i)

        print("Answer:", total)

    again = input("Do another calculation? (yes/no): ")
