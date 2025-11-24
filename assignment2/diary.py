# Task 1

try: 
    with open('diary.txt', 'a') as file:
        entry_1 = input("\nWhat happened today? ")
        file.write(entry_1 + '\n')
        first_prompt = True
        while True:
            if first_prompt:
                entry_2 = input("\nType 'Done for now' to stop or press Enter to continue. ")
                if entry_2.lower() == 'done for now':
                    file.write(entry_2 + '\n')
                    first_prompt = False
                    file.close()
                    break
                else:
                    entry_3 = input("\nWhat else? ")
                    file.write(entry_3 + '\n')
                
except Exception as e:
    import traceback;
    trace_back = traceback.extract_tb(e.__traceback__)
    stack_trace = list()
    for trace in trace_back:
        stack_trace.append(f'File : {trace[0]} , Line : {trace[1]}, Func.Name : {trace[2]}, Message : {trace[3]}')
    print(f"Exception type: {type(e).__name__}")
    message = str(e)
    if message:
        print(f"Exception message: {message}")
    print(f"Stack trace: {stack_trace}")
