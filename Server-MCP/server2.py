import requests

# Example GET request
url = "https://akssvc-horizon-purchase.ssl.imc-companies.com/purchase/_export_sbinfo"
response = requests.get(url)

print(response.status_code)
print(response.json()) 