"""Sample vulnerable application for scanner testing."""

import os
import subprocess
import ssl
import urllib3

# Eval Injection
user_code = input("Enter code: ")
result = eval(user_code)

# Command Injection
os.system("ls " + user_code)
subprocess.run(f"echo {user_code}", shell=True)

# SQL Injection
user_id = "1"
query = "SELECT * FROM users WHERE id=" + user_id
query2 = f"SELECT * FROM users WHERE id={user_id}"
query3 = "SELECT * FROM users WHERE name='%s'" % user_id
query4 = "DELETE FROM users WHERE id={}".format(user_id)

# HTTP without TLS
API_URL = "http://api.example.com/v1/data"

# Debug mode
DEBUG = True
app_config = {"debug": True}

# No certificate validation
response = requests.get("https://example.com", verify=False)
ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE
urllib3.disable_warnings()
