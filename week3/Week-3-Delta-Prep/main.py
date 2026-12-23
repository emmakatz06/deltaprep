
"""
number = int(input("Enter a number: "))
if number > 0:
  print("The number is positive.")
else:
  print("The number is not positive.")
print("Goodbye!")

on_floor1 = 7
if (on_floor1):
  print("The elevator is on Floor 1.")
else:
    print("The elevator is not on Floor 1.")

weather = input("What is the forecast for today? (rain/snow/sun) ")
if (weather == "rain"):
  print("Don’t forget your umbrella")
if (weather == "snow"):
  print("Enjoy your snow day")
else:
  print("Remember to wear sunscreen")

positive_integer = int(input("Enter a positive integer that is divisible by both 5 and 8: "))
if (positive_integer <= 0):
  print("Enter a positive number!")
elif (positive_integer % 8 == 0 and positive_integer % 5 == 0):
  print("You got it!")
elif ((positive_integer % 8 == 0 or positive_integer % 5 == 0) == False):
  print("Not even close!")
else:
  print("Close!")

for i in range(3):
  print("Hello")
  print("Goodbye")
  print("Goodbye")
  
for i in range(3): # outer loop
  print("Hello")
  for i in range(2): # inner loop
    print("Goodbye")
"""
import random
dice_rolls = int(input("How many times do you want to roll a six-sided die? "))
num_six = 0
for i in range(dice_rolls):
  i = i + 1
  roll = random.randint(1,6)
  if(roll == 6):
    num_six = num_six + 1
  print("Roll " + str(i) + ": " + str(roll))
if (num_six == 1):
  print("You got 1 six!")
else:
  print("You got " + str(num_six) + " sixes!")
    




    