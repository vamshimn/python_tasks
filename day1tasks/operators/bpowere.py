Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> base=float(input("enter base number"))
enter base number
Traceback (most recent call last):
  File "<pyshell#0>", line 1, in <module>
    base=float(input("enter base number"))
ValueError: could not convert string to float: ''
>>> 2
2
>>> base=float(input("enter base number"))
enter base number2
>>> exponent=float(input("enter exponent power"))
enter exponent power3
>>> result=base**exponent
>>> print("result",result)
result 8.0
