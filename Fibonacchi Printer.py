"""
Filename: fibonacci printer.py
Author: <Bryan Nunez>
Created: <11/23/26>
Instructor: Burgess
"""


def n_fibonacci():
  print("Enter a non negative whole number on the line below.")
  n = input()
  n = int(n)

  print("Generating a standard fibonacci sequence of", n, "elements.")

  first = 0
  second = 1

  for i in range(n):
    if i == 0:
      print(first, end="")
    else:
      print(",", first, end="")

    next_num = first + second
    first = second
    second = next_num

  print()



def main():
  print(
      "This program displays the standard Fibonacci sequence that is n elements"
      " long."
  )
  running = "y"
  while running == "y":
    n_fibonacci()
    running = input("Print another sequence? (y/N)\n").lower()
  print("Thank you for using this standard Fibonacci sequence printer!")


if __name__ == "__main__":
  main()
