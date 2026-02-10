# Assigning Different Variables
name = "Smita"
age = 15
is_student = True
weight = 38.5
string="12.5"

# Printing Different Variables and their Data Type
print("Name :", name)
print("Data Type of Name is", type(name))

print("Age :", age)
print("Data Type of Age is", type(age))

print("is_student :", is_student)
print("Data Type of is_student is", type(is_student))

print("Weight :", weight)
print("Data Type of weight is", type(weight))

print("String :", string)
print("Data Type of string is", type(string))

# Type casting to convert the datatype of variables
print("\n After Type Casting....")
age = str(age)
print(age)
print("Data Type of age is", type(age))
weight = int(weight)
print(weight)
print("Data Type of Weight is", type(weight))

string=float(string)
print(string)
print("Data type of string is", type(string))

#converting name to float will give an error as it is a string and can't be converted to a float
name=float(name)
print(name)
print("Data type of name is", type(name))