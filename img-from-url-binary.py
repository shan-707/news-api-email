import requests

url = "https://static.jojowiki.com/images/b/be/latest/20210512192332/Polnareff_SC_Infobox_Manga.png?20210512192332"

response = requests.get(url)

with open("polnareff.png", "wb") as f:
    f.write(response.content)