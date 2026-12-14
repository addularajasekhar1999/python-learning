#First Program
name = input("What is your name? ")
name = name.strip()
name = name.capitalize()

"""
we can able to write multi-line comments in python using triple quotes.
print("Hello, " + name)
"""
print("Hello,", name +"! Welcome to the world of Python programming.")

'''
Example:
Remove white spaces from the beginning and end of a string using the strip() method.
name = name.strip()
name = "   John Doe   "
output :
What is your name?       chinna   
Hello, chinna! Welcome to the world of Python programming.

'''

'''
Example:
Capatalize the first letter of a string using the capitalize() method.
name = name.capitalize()
output :
What is your name?        chinna  
Hello, Chinna! Welcome to the world of Python programming.

'''
