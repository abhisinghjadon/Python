def log_execute(func):
    def wrapper(*args, **kwargs):
        print(f"Before running {func.__name__}...")
        result = func(*args, **kwargs)
        print(f"After running {func.__name__}!")
        return result
    return wrapper

# cal = log_execution(cal)  
# print(cal(10, 20, 30))


@log_execute #optimize line
def cal(*args):
    print("Calculating sum...")
    return sum(args)

print("Result:", cal(10, 20, 30))