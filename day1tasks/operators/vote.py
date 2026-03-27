Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> age=int(input("enter your age:"))
enter your age:25
>>> if age>=18:
...     print("you are eligible to vote)
...           
SyntaxError: unterminated string literal (detected at line 2)
>>> if age>=18:
...     print("you are eligible to vote")
... else:
...     print("you are not eligible to vote")
... 
...     
you are eligible to vote
