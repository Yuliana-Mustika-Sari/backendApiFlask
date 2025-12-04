import json
import urllib.request

print('GET /generate/chaos')
print('-'*40)
resp = urllib.request.urlopen('http://127.0.0.1:5000/generate/chaos').read().decode()
print(resp)

print('\nPOST /evaluate')
print('-'*40)
req = urllib.request.Request('http://127.0.0.1:5000/evaluate', data=json.dumps({'sbox':[0,1,2,3]}).encode(), headers={'Content-Type':'application/json'})
resp2 = urllib.request.urlopen(req).read().decode()
print(resp2)
