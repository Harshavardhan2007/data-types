Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #datatype
>>> a=5
>>> type(a)
<class 'int'>
>>> b=6.5
>>> type(b)
<class 'float'>
>>> c='code'
>>> type(c)
<class 'str'>
>>> d="python"
>>> type(d)
<class 'str'>
>>> e='''course'''
>>> type(e)
<class 'str'>
>>> f=4+6j
>>> type(f)
<class 'complex'>
>>> g=4j
>>> type(g)
<class 'complex'>
>>> y=7+9i
SyntaxError: invalid decimal literal
>>> z=True
>>> type(z)
<class 'bool'>
>>> v=False
>>> type(v)
<class 'bool'>
>>> j="True"
>>> type(j)
<class 'str'>
>>> #data type conversons
>>> int(8)
8
>>> int(6.5)
6
>>> int("hello")
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    int("hello")
ValueError: invalid literal for int() with base 10: 'hello'
>>> int(4+6j)
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    int(4+6j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
int(True)
1
int(False)
0
#into float conversion
float(6)
6.0
float(6.5)
6.5
float("html")
Traceback (most recent call last):
  File "<pyshell#32>", line 1, in <module>
    float("html")
ValueError: could not convert string to float: 'html'
float(6+1j)
Traceback (most recent call last):
  File "<pyshell#33>", line 1, in <module>
    float(6+1j)
TypeError: float() argument must be a string or a real number, not 'complex'
float(True)
1.0
float(False)
0.0
#into string conversion
str(1)
'1'
str(6.5)
'6.5'
str("hello")
'hello'
str(5+6j)
'(5+6j)'
str(True)
'True'
str(False)
'False'
#into complex conversion
complex(5)
(5+0j)
complex(6.5)
(6.5+0j)
complex("hello")
Traceback (most recent call last):
  File "<pyshell#46>", line 1, in <module>
    complex("hello")
ValueError: complex() arg is a malformed string
complex(6+5j)
(6+5j)
complex(True)
(1+0j)
complex(False)
0j
#into boolean conversion
bool(1)
True
bool(2.3)
True
bool("harsha")
True
bool(1)
True
bool(0)
False
