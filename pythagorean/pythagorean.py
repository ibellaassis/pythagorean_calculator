
# trying functions

import math

question = input("What do you want to calculate? ")

if question == "Hypotenuse" or question == "hypotenuse":
  leg = int(input("What's the leg? "))
  leg2 = int(input("What's the leg? "))
  total = leg ** 2 + leg2 ** 2
  square_root = math.sqrt(total)
  print(f"The hypotenuse is: {square_root}")
elif question == "Leg" or question == "leg":
  leg = int(input("What's the leg? "))
  hypotenuse = int(input("What's the hypotenuse? "))
  total = leg ** 2 - hypotenuse ** 2
  square_root = math.sqrt(total)
  print(f"The missing leg is: {square_root}")
else:
  print("Unavailable option.")

  