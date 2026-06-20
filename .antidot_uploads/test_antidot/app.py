import os
import requests

DEBUG = True

def run_app(user_input):
    # Debug mode enabled (anti-pattern)
    if DEBUG:
        print("Debug mode active")

    # Eval injection vulnerability
    result = eval(user_input)
    print("Result:", result)

    # HTTP without TLS
    r = requests.get("http://example.com")
    print(r.text)

if __name__ == "__main__":
    data = input("Enter input: ")
    run_app(data)