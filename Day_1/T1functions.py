''' functions are majorly used to deal with reusability of code: majorly two types of functions 1) built in 2) user-defined
'''

def greet():
    print("Hello World")        # 1 BASIC FUNCTION 

greet()



def greet_user(name):
    print("Hello,", name)      # 2 FUNCTION WITH PARAMETERS

greet_user("Dev")



def add(a, b):              # 3 FUNCTION WITH VALUE RETURNING
    return a + b

result = add(2, 3)
print("Addition:", result)




def total_sum(*numbers):
    return sum(numbers)       # 4 FUNCTION WITH *args 

print("Sum:", total_sum(1, 2, 3, 4))



def user_info(**details):
    for key, value in details.items():    # 5 FUNCTION WITH **kwargs keyword arguments
        print(key, ":", value)

user_info(name="Devansh", age=21, city="Anand")


def my_decorator(func):
    def wrapper():
        print("FIRST CALL")
        func()
        print("LAST CALL")     #DECORATOR USING FUNCTIONS
    return wrapper

@my_decorator
def hi():
    print("Hi!")

hi()



def outer_function(text):
    def inner_function():
        print("Inner function:", text)     #NESTED FUNCTIONS
    inner_function()

outer_function("THIS IS outer function")
