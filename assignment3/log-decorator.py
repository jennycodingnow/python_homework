#Task 1
import logging
logger = logging.getLogger(__name__ + "_parameter_log")
logger.setLevel(logging.INFO)
logger.addHandler(logging.FileHandler("./decorator.log","a"))


def logger_decorator(func):
    def wrapper(*args, **kwargs):
        # To write a log record: 
        logger.log(logging.INFO, "function: " + func.__name__)
    

        if args:
            logger.log(logging.INFO, "positional parameters: " + str(args) )
        else: 
            logger.log(logging.INFO, "positional parameters: " + "None")

        if kwargs:
            logger.log(logging.INFO, "keyword parameters: " + str(kwargs) )
        else: 
            logger.log(logging.INFO, "keyword parameters: " + "None" )
        
        value = func(*args, **kwargs)

        logger.log(logging.INFO, f"return: {value}")
        return value
    return wrapper


@logger_decorator
def called_function():
    print("Hello, World!")

@logger_decorator
def all_positional(*args):
    return True

@logger_decorator
def all_keyword(**kwargs):
    return logger_decorator


called_function()
all_positional(5, 3, 2)
all_keyword(name = "Berry", age = 25)
