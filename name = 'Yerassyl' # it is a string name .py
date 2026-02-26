name = 'Yerassyl' # it is a string name is a variable that stores the name of a person
surname = "Karboz" # it is a string
#Variable names can only start with a letter or an underscore (_), not a number.
#Variable names can only contain alphanumeric characters (a-z, A-Z, 0-9) and underscores (_).
#Variable names are case-sensitive — age, Age, and AGE are all considered unique.
#Variable names cannot be one of Python's reserved keywords such as if, class, or def.
my_variable_name = 'freeCodeCamp'
user_age = 30
age = 23
x = 56 # What do you mean by x?
print('Hello world!') # Hello world!
print('My favorite colors are', 'blue', 'green', 'red')

# Output: My favorite colors are blue green red
name = 'John Doe' # Python knows this is a string
age = 25 # Python knows this is an integer
my_integer_var = 10
print('Integer:', my_integer_var) # Integer: 10
my_float_var = 4.50
print('Float:', my_float_var) # Float: 4.5
my_string_var = 'hello'
print('String:', my_string_var) # String: hello
my_boolean_var = True
print('Boolean:', my_boolean_var) # Boolean: True
my_set_var = {7, 5, 8}
print('Set:', my_set_var) # Set: {7, 5, 8}
my_dictionary_var = {'name': 'Alice', 'age': 25}
print('Dictionary:', my_dictionary_var) # Dictionary: {'name': 'Alice', 'age': 25}
my_tuple_var = (7, 5, 8)
print('Tuple:', my_tuple_var) # Tuple: (7, 5, 8)
my_range_var = range(5)
print('Range:', my_range_var) # Range: range(0, 5)
my_list = [22, 'Hello world', 3.14, True]
print(my_list) # [22, 'Hello world', 3.14, True]
my_none_var = None
print('None:', my_none_var) # None: None
my_var_1 = 'Hello world'
my_var_2 = 21

print(type(my_var_1)) # <class 'str'>
print(type (my_var_2)) # <class 'int'>
# The isinstance() function checks if the object (first argument) is an instance or subclass of classinfo class (second argument).
isinstance('Hello world', str) # True
isinstance(True, bool) # True
isinstance(42, int) # True
isinstance('John Doe', int) # False
my_str_4 = '''Another
multiline
string'''
msg = "It's a sunny day"
quote = 'She said, "Hello World!"'
msg = 'It\'s a sunny day'
quote = "She said, \"Hello!\""
my_str = 'Hello world'

print('Hello' in my_str)  # True
print('hey' in my_str)    # False
print('hi' in my_str)    # False
print('e' in my_str)  # True
print('f' in my_str)  # False
my_str = 'Hello world'
print(len(my_str))  # 11
my_str = "Hello world"

print(my_str[0])  # H
print(my_str[6])  # w
my_str = 'Hello world'
print(my_str[-1])  # d
print(my_str[-2]) # l
greeting = 'hi'
greeting = 'hello'
print(greeting) # hello
greeting = 'hi'
greeting[0] = 'H' # TypeError: 'str' object does not support item assignment
my_str_1 = 'Hello'
my_str_2 = "World"

str_plus_str = my_str_1 + ' ' + my_str_2
print(str_plus_str) # Hello World
name = 'John Doe'
age = 26

name_and_age = name + age
print(name_and_age) # TypeError: can only concatenate str (not "int") to str
name = 'John Doe'
age = 26

name_and_age = name + str(age)
print(name_and_age) # John Doe26
name = 'John Doe'
age = 26

name_and_age = name  # Start with the name
name_and_age += str(age)  # Append the age as string

print(name_and_age)  # John Doe26
name = 'John Doe'
age = 26
name_and_age = f'My name is {name} and I am {age} years old'
print(name_and_age) # My name is John Doe and I am 26 years old

num1 = 5
num2 = 10
print(f'The sum of {num1} and {num2} is {num1 + num2}') # The sum of 5 and 10 is 15