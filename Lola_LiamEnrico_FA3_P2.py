# Imports sys to help end the program after errors.
import sys

# Asks how many days it was late.
days = input("How many days late?")

# Detects if there is no input.    
if not days:
    print("You did not input anything. Please input something.")
    sys.exit()
 
# Checks if it is a decimal.
try:
    fltinput = float(days)

    if not fltinput.is_integer():
          print("It must be a whole number.")
          sys.exit() 
          
# If its not a float, it must be a letter.    
except ValueError:
    print ("Please input only numbers, no letters.")
    sys.exit()
    
days = int(days)

# Checks if negative.    
if days < 0:
    print("Input cannot be less than 0. Try Again.")
    sys.exit()

# If it passed all the checks, asks if its a reference book.
isRbook = input("Is it a reference book? (yes/no)").lower().strip()

# Checks if the input was yes or no, and converts it to lowercase.
if isRbook in ["yes", "no"] : 
    print("Days late:", days)
    print("Reference book:", isRbook)

# If none of those, it gives an error message.
else:
    print("Please type yes or no only.")
    sys.exit()
 
# Calculates the fee.   
if days == 0:
    fee = 0
    
elif 1 <= days <= 7:  
    fee = 5 * days
    
else: 
    fee = 50

if isRbook == "yes":
    fee = fee * 2
    
# Prints the final fee.   
print("Fee to pay:", fee)

