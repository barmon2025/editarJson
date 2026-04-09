import urllib.parse
import requests
import os

main_api = "https://www.mapquestapi.com/directions/v2/directions/route?"
key ="mDXSbGgzkqA1p7onrkv9XQq4a1y76q5s"




while True:

    orig = input("Origen: ")
    if orig == "s":
        break
    dest = input("Destino: ")
    if dest == "s":
        break

    clear = lambda: os.system('cls' )
    clear()


    url = main_api + urllib.parse.urlencode({"key": key, "from": orig, "to": dest})
    print("URL: ", (url))
    #json_data = requests.get(url).json()