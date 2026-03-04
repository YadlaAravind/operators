Python 3.11.4 (tags/v3.11.4:d2340ef, Jun  7 2023, 05:45:37) [MSC v.1934 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
#arithematic
a=5
b=5
a//b
1
a**b
3125
#comparsion
a=5
b=6
a==5
True
a==5
True
a==b
False
a>b
False
#assignment
a=5
b=6
a+=6

a
11
b+=6
b
12
b*=6
b
72
#logical
a=5
b=6
print((a==b) and (a>=b))
False
False
False
print((a!=b) or (a<=b))
True
print(a>b) not
SyntaxError: incomplete input
SyntaxError: incomplete input
SyntaxError: incomplete input
not False
True
#identify
a=5
if type(a) is int:
    prtint(yes)

    
Traceback (most recent call last):
  File "<pyshell#35>", line 2, in <module>
    prtint(yes)
NameError: name 'prtint' is not defined. Did you mean: 'print'?
print(yes)
Traceback (most recent call last):
  File "<pyshell#36>", line 1, in <module>
    print(yes)
NameError: name 'yes' is not defined
print("yes")
yes

a=7
if type(a) is not float:
    print("yes")

    
yes
#membership
>>> a=[1,2,4,5,67]
>>> if 20 in a:
...     print(20)
... 
...     
>>> 
>>> if 2 in a:
...     print(2)
... 
...     
2
>>> if 4 in a:
...     print(4)
... 
...     
4
>>> #bitwise
>>> a=4
>>> b=9
>>> bin(a)
'0b100'
>>> bin(b)
'0b1001'
>>> a&b
0
>>> a<<b
2048
>>> a~b
SyntaxError: invalid syntax
>>> `b
SyntaxError: invalid syntax
>>> a|b
13
>>> a=6
>>> b=7
>>> a&b
6
>>> a|b
7
>>> a^b
1
