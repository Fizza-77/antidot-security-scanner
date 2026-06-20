import requests
import ssl
import urllib3

def fetch_data():
    # HTTP without TLS
    requests.get("http://insecure-site.com")

    # No certificate validation (VERY IMPORTANT test case)
    requests.get("https://self-signed.badssl.com", verify=False)

    # Disable SSL warnings (bad practice)
    urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)

def unsafe_ssl():
    import ssl
    context = ssl._create_unverified_context()
    return context