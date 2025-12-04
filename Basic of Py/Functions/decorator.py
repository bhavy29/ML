def my_deco(func):
    def wrapper():
        print("Something is happening before the function is called")
        func()
        print("Something is happening after the function is called")
    return wrapper

@my_deco
def say_Hello():
    print("Hello")

say_Hello()

# O/P
'''
Something is happening before the function is called
Hello
Something is happening after the function is called
'''