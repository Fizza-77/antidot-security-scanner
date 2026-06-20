import os

def login(command):
    # Command injection vulnerability
    os.system(command)

def debug_login(user_input):
    DEBUG = True
    if DEBUG:
        print("Logging in user:", user_input)

    # Another eval issue
    exec("print('User: ' + user_input)")