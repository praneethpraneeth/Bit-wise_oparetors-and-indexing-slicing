Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#indexing
a="vijayawada"
a[5]
'a'
a[-3]
'a'
a[0]+a[1]+a[2]+a[3]+a[4]+a[5]
'vijaya'
a="i am in class"
a[8]+a[9]+a[10]+a[11]+a[12]
'class'
a[5]+a[6]
'in'
a[1]+a[4]+a[7]
'   '
>>> a[0]+a[2]+a[3]+a[5]+a[6]+a[8]+a[9]+a[10]+a[11]+a[12]
'iaminclass'
>>> a="simple is better than complex"
>>> 
>>> [
...     

>>> a[22]+a[23]=a[24]+a[25]+a[26]+a[27]+a[28]
SyntaxError: cannot assign to expression here. Maybe you meant '==' instead of '='?
>>> 
>>> 
>>> 
>>> a[22]+a[23]+a[24]+a[25]+a[26]+a[27]+a[28]
'complex'
>>> a[10]+a[11]+a[12]+a[13]+a[14]+a[15]
'better'
>>> a[0]+a[1]+a[2]+a[3]+a[4]+a[5]
'simple'
>>> b="vijayawada is a royal city"
>>> b[22]+b[23]+b[24]+b[25]
'city'
>>> 
>>> 
>>> a=codegnan it solutions
SyntaxError: invalid syntax
>>> a="codegnan it solutions"
>>> a[-9]+a[-8]+a[-7]+a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+[-1]
Traceback (most recent call last):
  File "<pyshell#32>", line 1, in <module>
    a[-9]+a[-8]+a[-7]+a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+[-1]
TypeError: can only concatenate str (not "list") to str
>>> a[-9]+a[-8]+a[-7]+a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'solutions'
>>> b="vizag is a city of destiny"
>>> a[-7]+a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'lutions'
>>> b[-7]+a[-6]+a[-5]+a[-4]+a[-3]+a[-2]+a[-1]
'dutions'
>>> b[-7]+b[-6]+b[-5]+b[-4]+b[-3]+b[-2]+b[-1]
'destiny'
>>> b[-15]+b[-14]+b[-13]+b[-12]
'city'

#slicing
a="codegnan"
a[0:3]
'cod'
a[0:4]
'code'
a[:4]
'code'
a[4:]
'gnan'

a="work hard until you succeed"

a[20:27]
'succeed'
a[10:15]
'until'
a=[0:5]
SyntaxError: invalid syntax
a[0:5]
'work '
a[0:4]
'work'

>>> b="the art of code"
>>> a[-1:-5]
''
>>> b[-1:-5]
''
>>> a[-5:]
'cceed'
>>> b[-15:-12]
'the'
>>> b[-11:-8]
'art'
>>> b[-7:-8]
''
>>> b[-7:-5]
'of'
>>> b[-4;]
SyntaxError: invalid syntax
>>> b[-4:]
'code'
>>> b[-15:]
'the art of code'

