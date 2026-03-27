Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> num1=float(input("enter first number"))
enter first number10.6
>>> num2=float(input("enter second number:"))
enter second number:5.3
>>> if num1>num2
SyntaxError: expected ':'
>>> if num1>num2:
...     print("first number greater than second number")
... elif num1<num2:
...     print("second number grater than first number")
... else:
...     print("both numbers are equal")
... 
first number greater than second number
