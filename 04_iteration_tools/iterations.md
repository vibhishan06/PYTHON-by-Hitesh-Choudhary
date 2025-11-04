PS C:\Users\VINAMRA SHUKLA\OneDrive\Desktop\PYTHON\PYTHON by Hitesh Choudhary\04_iteration_tools> ls


    Directory: C:\Users\VINAMRA SHUKLA\OneDrive\Desktop\PYTHON\PYTHON by Hitesh Choudhary\04_iteration_tools


Mode                 LastWriteTime         Length Name
----                 -------------         ------ ----
-a----        09-10-2025     19:50             74 chai.py


PS C:\Users\VINAMRA SHUKLA\OneDrive\Desktop\PYTHON\PYTHON by Hitesh Choudhary\04_iteration_tools> python
Python 3.13.7 (tags/v3.13.7:bcee1c3, Aug 14 2025, 14:15:11) [MSC v.1944 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license" for more information.
Ctrl click to launch VS Code Native REPL
>>> f = open('chai.py')
>>> f.readline()
'import time\n'
>>> 
>>> f.readline()
'print("Chai is here!")\n'
>>> f.readline()
'username = "Vinamra"\n'
>>> f.readline()
'print(username)'
>>> f.readline()
''
>>> 
>>> f = open('chai.py')
>>> f.__next__()
'import time\n'
>>> f.__next__()
'print("Chai is here!")\n'
>>> f.__next__()
'username = "Vinamra"\n'
>>> f.__next__()
'print(username)'
>>> f.__next__()
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    import platform
    ^^^^^^^^^^^^
StopIteration
>>>
>>> 
>>> for line in open('chai.py'):
...     print(line)
... 
import time

print("Chai is here!")

username = "Vinamra"

print(username)
>>> for line in open('chai.py'):
...     print(line, end = '')
... 
import time
print("Chai is here!")
username = "Vinamra"
print(username)>>>
>>> 
>>> f = open('chai.py')
>>> while True:
...     line = f.readline()
...     if not line: break
...     print(line, end = '')
... 
import time
print("Chai is here!")
username = "Vinamra"
print(username)>>>
>>> 
>>> test = "Vinamra"
>>> if not test:
...     print("chai")
... 
>>> test = ""
>>> if not test:
...     print("chai")
... 
chai
>>>
>>> mylist = [1, 2, 3, 4]
>>> I = iter(myList)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    import platform
             ^^^^^^
NameError: name 'myList' is not defined. Did you mean: 'mylist'?
>>> I = iter(mylist)
>>> I
<list_iterator object at 0x000002054BA4CA60>
>>> I.__next__()
1
>>> I.__next__()
2
>>> I.__next__()
3
>>> I.__next__()
4
>>> I
<list_iterator object at 0x000002054BA4CA60>
>>> I
<list_iterator object at 0x000002054BA4CA60>
>>> I.__next__()
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    import platform
    ^^^^^^^^^^^^
StopIteration
>>>
>>> f = open('chai.py')
>>> iter(f) is f
True
>>> iter(f) is f.__iter__()
True
>>>
>>> 
>>> myNewList = [1, 2, 3]
>>> iter(myNewList) is myNewList
False
>>>
>>> 
>>> D = {'a': 1, 'b': 2}
>>> for keys in D.keys():
...     print(key)
... 
Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
    import sys
           ^^^
NameError: name 'key' is not defined. Did you mean: 'keys'?
>>> for key in D.keys(): 
...     print(key)
... 
a
b
>>> I = iter(D)
>>> I
<dict_keyiterator object at 0x000002054BA46BB0>
>>> next(I)
'a'
>>> next(I)
'b'
>>> next(I)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    import platform
    ^^^^^^^
StopIteration
>>>
>>> 
>>> range(0, 5)
range(0, 5)
>>> R = range(5)
>>> R
range(0, 5)
>>> I = iter(R)
>>> next(I)
0
>>> next(I)
1
>>> next(I)
2
>>> next(I)
3
>>> next(I)
4
>>> next(I)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    import platform
    ^^^^^^^
StopIteration