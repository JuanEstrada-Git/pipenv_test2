import requests

def get_ip():
    response = requests.get("https://httpbin.org/ip")
    return response.json()["origin"]
    