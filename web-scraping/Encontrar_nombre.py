import urllib.request, urllib.parse, urllib.error
from bs4 import BeautifulSoup
import ssl

ctx= ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

url = input ('Enter-')
posicion = input ('INTRODUCE LA POSICION: ')
posicion = int(posicion)
veces = input ('INTRODUCE CUANTAS VECES: ')
veces = int(veces)
for x in range(veces):
    html = urllib.request.urlopen(url, context=ctx).read()
    soup = BeautifulSoup(html, 'html.parser')
    tags = soup('a')
    enlace = tags[posicion - 1]
    url = enlace.get('href', None)
    print ('Enlaces:', url)

