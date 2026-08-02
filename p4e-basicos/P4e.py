import urllib.request, urllib.parse
import json, ssl

urlbase = 'http://py4e-data.dr-chuck.net/opengeo?'

ctx = ssl.create_default_context()
ctx.check_hostname = False
ctx.verify_mode = ssl.CERT_NONE

while True:
    address = input('Enter location: ')
    if len(address) < 1: break

    address = address.strip()
    parametro = dict()
    parametro['q'] = address

    url = urlbase + urllib.parse.urlencode(parametro)

    print('Retrieving', url)
    uh = urllib.request.urlopen(url, context=ctx)
    datos = uh.read().decode()
    print('Retrieved', len(datos), 'characters')

    try:
        js = json.loads(datos)
    except:
        js = None

    if not js or 'features' not in js:
        print('==== Download error ====')
        print(datos)
        break

    if len(js['features']) == 0:
        print('==== Object not found ====')
        print(datos)
        break

    plus_code = js['features'][0]['properties']['plus_code']
    print('Plus code', plus_code)