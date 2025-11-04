>>> tea_varities = ["Black", "Green", "Oolong", "White"]
>>> tea_varities
['Black', 'Green', 'Oolong', 'White']
>>> print(tea_varities[0])
Black
>>> print(tea_varities[1]) 
Green
>>> print(tea_varities[-1])
White
>>> print(tea_varities[1:3])
['Green', 'Oolong']
>>> print(tea_varities[:2]) 
['Black', 'Green']
>>> print(tae_varities[2:])
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    import platform
          ^^^^^^^^^
NameError: name 'tae_varities' is not defined. Did you mean: 'tea_varities'?
>>> print(tea_varities[2:])
['Oolong', 'White']
>>> tea_varities[3] = "Herbal"
>>> print(tea_varities)
['Black', 'Green', 'Oolong', 'Herbal']
>>> tea_varities[1:2]
['Green']
>>> tea_varities[1:2] = "Lemon"
>>> print(tea_varities
... )
['Black', 'L', 'e', 'm', 'o', 'n', 'Oolong', 'Herbal']
>>> tea_varities = ["Black", "Green", "Oolong", "White"]
>>> tea_varities
['Black', 'Green', 'Oolong', 'White']
>>> tea_varities[1:2]
['Green']
>>> tea_varities[1:2] = ["Lemon"]
>>> tea_varities
['Black', 'Lemon', 'Oolong', 'White']
>>> tea_varities
['Black', 'Lemon', 'Oolong', 'White']
>>> tea_varities[1:3]
['Lemon', 'Oolong']
>>> tea_varities[1:3] = ["Green", "Masala"]
>>> tea_varities
['Black', 'Green', 'Masala', 'White']
>>> tea_varities[1:1]
[]
>>> tea_varities[1:1] = ["Test", "Test"]
>>> tea_varities
['Black', 'Test', 'Test', 'Green', 'Masala', 'White']
>>> tea_varities[1:2]
['Test']
>>>
>>> tea_varities[1:3]
['Test', 'Test']
>>> tea_varities[1:3] = []
>>> tea_varities
['Black', 'Green', 'Masala', 'White']
>>> for tea in tea_varities:
...     print(tea)
... 
Black
Green
Masala
White
>>> for tea in tea_varities:
...     print(tea, end="-")
... 
Black-Green-Masala-White->>> 
>>> tea_varities
['Black', 'Green', 'Masala', 'White']
>>> if "Oolong" in tea_varities:
...     print("I have Oolong Tea")
... 
>>> tea_varities.append("Oolong")
>>> tea_varities
['Black', 'Green', 'Masala', 'White', 'Oolong']
>>> if "Oolong" in tea_varities:
...     print("I have Oolong Tea")
... 
I have Oolong Tea
>>> tea_varities
['Black', 'Green', 'Masala', 'White', 'Oolong']
>>> tea_varities.pop()
'Oolong'
>>> tea_varities
['Black', 'Green', 'Masala', 'White']
>>> tea_varities.remove("Green")
>>> tea_varities
['Black', 'Masala', 'White']
>>> tea_varities 
['Black', 'Masala', 'White']
>>> tea_varities.insert(1, "Green")
>>> tea_varities
['Black', 'Green', 'Masala', 'White']
>>> tea_varities_copy = tea_varities.copy()
>>> tea_varities_copy
['Black', 'Green', 'Masala', 'White']
>>> tea_varities_copy.append("Lemon")
>>> tea_varities
['Black', 'Green', 'Masala', 'White']
>>> tea_varities_copy
['Black', 'Green', 'Masala', 'White', 'Lemon']
>>>
>>> 
>>> range(10)
range(0, 10)
>>> print(range(10))
range(0, 10)
>>> y = range(10)
>>> y
range(0, 10)
>>> squared_num = [x**2 for x in range(10)]
>>> squared_num
[0, 1, 4, 9, 16, 25, 36, 49, 64, 81]
>>> cube_num = [y**3 for y in range(5)]
>>> cube_num
[0, 1, 8, 27, 64]