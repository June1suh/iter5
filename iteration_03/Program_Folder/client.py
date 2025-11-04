import requests

BASE = "http://127.0.0.1:5000"

def show(title, data):
    print(f"\n=== {title} ===")
    print(data)

def main():
    # 1) Home (HTML)
    r = requests.get(f"{BASE}/")
    show("HOME (HTML)", r.text)

    # 2) All items (JSON)
    r = requests.get(f"{BASE}/api/items")
    show("ALL ITEMS (JSON)", r.json())

    # 3) One item via route parameter
    r = requests.get(f"{BASE}/api/items/2")
    show("ITEM WITH ID=2", r.json())

    # 4) Query parameter search
    r = requests.get(f"{BASE}/api/search", params={"category": "hardware"})
    show("SEARCH category=hardware", r.json())

if __name__ == "__main__":
    main()
