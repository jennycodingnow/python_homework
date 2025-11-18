# Task 1
def hello ():
    return "Hello!"

# Task 2
def greet (name):
    return f"Hello, {name}!"

# Task 3
def calc (a,b,c="default"):
    result = 0
    try: 
        match c:
            case "add":
                result = a+b
            case "divide":
                result = a/b
            case "subtract":
                result = a-b
            case "modulo":
                result = a%b
            case "multiply":
                result = a*b
            case _: 
                result = a*b
        return result

    except ZeroDivisionError:
        return "You can't divide by 0!"
    except TypeError:
        return "You can't multiply those values!"
    

# Task 4
def data_type_conversion(value,data_type):
    try:
        if data_type == "int":
            return int(value)
        elif data_type == "float":
            return float(value)
        else:  
            return str(value)
        
    except Exception as e:
        return f"You can't convert {value} into a {data_type}."
    
# Task 5
def grade (*args):
    try: 
        score = round(sum(args)/len(args))
    
        if score>=90:
            return "A"
        elif 80 <= score <= 89:
            return "B"
        elif 70 <= score <= 79:
            return "C"
        elif 60 <= score <= 69:
            return "D"
        else: 
            return "F"
    except TypeError as e:
        return "Invalid data was provided."

# Task 6
def repeat(string, count):
    new = ""
    for i in range(1,count):
        new =string*count
    return new


# Task 7
def student_scores(rank = "default", **kwargs):
    total = 0
    top_score = float('-inf')
    top_student = None
    if not kwargs:
        return None
    
    for student, score in kwargs.items():
        total+=score
        if score>top_score:
            top_score=score
            top_student = student

    if rank == "mean":
        return total/len(kwargs)
    else:
        return top_student

# Task 8
def titleize(title):
    little_words = "a", "on", "an", "the", "of", "and", "is", "in"
    words = title.split()
    new_title = ""

    for i, word in enumerate(words):
        if word in little_words and i == 0:
            new_title += word.capitalize()
        elif word in little_words and i == len(words) - 1:
            new_title += word.capitalize()
        elif word not in little_words:
            new_title += word.capitalize()
        else:
            new_title += word
        new_title += " "
    return new_title.strip()

# Task 9

def hangman(secret, guess):
    new_string = ""
    for i, c, in enumerate(secret):
        if c in guess:
            new_string+=secret[i]
        else:
            new_string+="_"
    return new_string

# Task 10
def pig_latin(text):  
    vowels ="aeiou"
    words = text.split()
    result = []

    for word in words:
        if word[0] in vowels:
            result.append(word+"ay")
        else: 
            i=0
            while i<len(word) and word[i] not in vowels:
                if word[i]=="q" and i+1<len(word) and word[i+1]=="u":
                    i+=2
                else:
                    i+=1

            result.append(word[i:]+word[:i]+"ay")
    return " ".join(result)    



# print(hello()) 
# print(greet("Sandy"))
# print(calc(1,2))
# print(data_type_conversion("5.5", "float"))
# print(grade(75,85,95))
# print("To",10)
print(titleize("after on"))