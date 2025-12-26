import requests

def get_ip():
    try:
        response = requests.get("https://httpbin.org/ip", timeout=5)
        response.raise_for_status()
        data = response.json()
        return data["origin"]
    except requests.execeptions.RequestException as e:
        return f"Error fetching IP: {e}"
