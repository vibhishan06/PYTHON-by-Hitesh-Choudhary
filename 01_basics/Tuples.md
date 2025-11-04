>>> tea_types = ("Black", "Green", "Oolong")
>>> tea_types
('Black', 'Green', 'Oolong')
>>> tea_types[0]
'Black'
>>> tea_types[-1]
'Oolong'
>>> tea_types[1:]
('Green', 'Oolong')
>>> tea_types[0] 
'Black'
>>> tea_types[0] = "Lemon"
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    import platform
    ^^^^^^^^^^^^
TypeError: 'tuple' object does not support item assignment
>>> 
>>> len(tea_types)
3
>>> more_tea = ("Herbal", "Earl Grey")
>>> all_tea = more_tea + tea_types
>>> all_tea
('Herbal', 'Earl Grey', 'Black', 'Green', 'Oolong')
>>> if "Green" in all_tea:
...     print("I have Green Tea")
... 
I have Green Tea
>>>      
>>> more_tea = ("Herbal", "Earl Grey", "Herbal")
>>> more_tea
('Herbal', 'Earl Grey', 'Herbal')
>>> more_tea.count("Herbal")
2
>>> more_tea.count("Herb")
0
>>> tea_types
('Black', 'Green', 'Oolong')
>>> (black. green, Oolong) = tea_types
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
    import platform
ValueError: too many values to unpack (expected 2)
>>>
>>> tea_types
('Black', 'Green', 'Oolong')
>>> (black, green, Oolong) = tea_types
>>> black
'Black'
>>> green
'Green'
>>> Oolong
'Oolong'
>>> type(tea_types)
<class 'tuple'>