import requests

city = input("Şehir gir: ")

url = f"https://wttr.in/{city}?format=3"

response = requests.get(url)

if response.status_code == 200:
    print("Hava Durumu:")
    print(response.text)
else:
    print("Veri alınamadı")