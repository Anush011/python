#  No argument no return
def add():
    a = int(input("Enter first no:"))
    b = int(input("Enter second no:"))
    print("sum",a+b)

# # With Argument No return
def add(a,b):
    c = a+b
    print("Addition is",c)
    add(3,5)

# # No ARgument with return
def add():
    a = int(input("Enter first no:"))
    b = int(input("Enter second no:"))
    c = a+b
    return c
# #  with argument with return
def add(a,b):
    c = a+b
    return c

a = int(input("Enter first no:"))
b = int(input("Enter second no:"))
x = add(a,b)
print("addition",x)
