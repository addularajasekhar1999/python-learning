'''#First Program
name = input("What is your name? ")
name = name.strip()
name = name.capitalize()
name = name.title()

"""
we can able to write multi-line comments in python using triple quotes.
print("Hello, " + name)
"""
print("Hello,", name +"! Welcome to the world of Python programming.")

'''
'''Example:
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
'''
example:
Capatalize the first letter of each word in a string using the title() method.
name = name.title()

output :
What is your name?        arjun king
Hello, Arjun King! Welcome to the world of Python programming.

name = name.strip().title()
we can also combine the methods to remove white spaces and capitalize the first letter of each word in a string.

name = input("What is your name? ").strip().title() - we can also combine the methods to remove white spaces and capitalize the first letter of each word in a string. 
'''

#Example:

'''def is used for defining a function in python.
A function is a block of code that performs a specific task and can be reused multiple times in a program. 
Functions help to organize code, improve readability, and reduce redundancy.'''
'''
def hello():
    print("hello")

name = input("What is your name? ").strip().title()
hello()
print(name)

output :
What is your name? Arjun
hello
Arjun

-------------------------------------
'''


 
