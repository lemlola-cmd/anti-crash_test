# Imports sys to help end the program after errors.
import sys

# Asks how many points
points = input("How many points?")

# Detects if there is no input.    
if not points:
    print("You did not input anything. Please input something.")
    sys.exit()
 
# Checks if it is a decimal.
try:
    fltpoint = float(points)

    if not fltpoint.is_integer():
          print("It must be a whole number.")
          sys.exit() 
          
# If its not a float, it must be a letter.    
except ValueError:
    print ("Please input only numbers, no letters.")
    sys.exit()
    
points = int(points)

# Checks if negative.    
if points < 0:
    print("Input cannot be less than 0. Try Again.")
    sys.exit()

# Prints the points that was inputted if it passed all the checks.
print("Points added:", points)

# Checks if points are less than 100. Gives no bonus points if it does pass.
if points < 100:  
    bonus = 0
# Checks if points are equal than 100. Gives 5 bonus points if it does pass.    
elif points == 100:
    bonus = 5
# Checks if points are more than 100. Gives 10 bonus points if it does pass.
elif points > 100:  
    bonus = 10
  
# Computes and prints the answer.
print("Bonus given:", bonus)
allinall = points + bonus
print("New total:",allinall )
    


