from api.fetch import get_ip

def main():
    ip = get_ip()
    print(f"Your IP address is {ip}")

if __name__ == "__main__":
    main()