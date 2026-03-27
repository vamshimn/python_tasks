Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> num=100
>>> num_str=str(num)
>>> print("the number is",+,num_str)
SyntaxError: invalid syntax
>>> print("the number is", + num_str)
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    print("the number is", + num_str)
TypeError: bad operand type for unary +: 'str'
>>> print("the number is :" + num_str)
the number is :100
