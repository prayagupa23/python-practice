#Decorator program
def my_decorator(func):
    def wrapper():
        print("Execution started")
        func()
        print("Execution completed")

    return wrapper

@my_decorator
def welcome():
    print("Welcome to Python")

welcome()