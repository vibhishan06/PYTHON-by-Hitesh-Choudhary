# username = "chaiaurcode"        # Global scope

# def func():
#     username = "chai"       # Local scope
#     print(username)         # Output: chai

# print(username)             # Output: chaiaurcode
# func()                       # Output: chai



# x = 99                      # global scope

# def func2(y):               # local scope
#     z = x + y               # accessing global variable inside local scope
#     return z        # returning the result

# result = func2(1)
# print(result)         # Output: 100




# x = 99

# def func3():
#     global x               # declaring x as global      # do not do this unless necessary
#     x = 12              # modifying the global variable

# func3()
# print(x)         # Output: 12


# x = 99                # global scope

# def f1():
#     x = 88            # local scope of f1  # shadowing the global x       # if we comment this line, f2 will access the global x
#     def f2():
#         print(x)     # accessing x from f1's local scope
#     return f2       # returning the function f2
       
# myResult = f1()
# myResult()       # Output: 88




# def chaicoder(num):               # higher-order function 
#     def actual(x):      # nested function 
#         return x ** num
#     return actual

# f = chaicoder(2)      # f is now a function that squares its input
# g = chaicoder(3)      # g is now a function that cubes its input

# print(f(3))    # Output: 9 (3 squared)
# print(g(3))    # Output: 27 (3 cubed)
