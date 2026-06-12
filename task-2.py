import requests
from bs4 import BeautifulSoup

url = input("Enter website URL: ")

try:
    response = requests.get(url)
    print("Status Code:", response.status_code)

    soup = BeautifulSoup(response.text, "html.parser")

    forms = soup.find_all("form")
    print(f"\nForms found: {len(forms)}")

    for i, form in enumerate(forms, 1):
        print(f"\nForm {i}:")
        print("Action:", form.get("action"))
        print("Method:", form.get("method"))

    print("\nSecurity Headers Check:")

    headers = [
        "Content-Security-Policy",
        "X-Frame-Options",
        "Strict-Transport-Security"
    ]

    for header in headers:
        if header in response.headers:
            print(f"✓ {header} present")
        else:
            print(f"✗ {header} missing")

except Exception as e:
    print("Error:", e)