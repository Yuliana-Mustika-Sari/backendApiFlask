# Backend S-box API

Run the Flask API from the project root (`D:\backendflask`).

Recommended (runs package imports correctly):

```pwsh
python -m backend.app
```

Endpoints

- `GET /` - health check
- `GET /generate/random` - generates a random S-box
- `GET /generate/chaos` - generates a chaos-based S-box
- `POST /evaluate` - evaluate metrics for a provided S-box (JSON body)
  - Body example: `{"sbox": [0,1,2,3,...]}`

Test examples

PowerShell (Invoke-RestMethod):

```pwsh
# GET chaos
Invoke-RestMethod http://127.0.0.1:5000/generate/chaos

# POST evaluate
Invoke-RestMethod -Uri http://127.0.0.1:5000/evaluate -Method Post -Body (ConvertTo-Json @{ sbox = @(0,1,2,3) }) -ContentType 'application/json'
```

curl examples:

```pwsh
curl http://127.0.0.1:5000/generate/chaos
curl -X POST http://127.0.0.1:5000/evaluate -H "Content-Type: application/json" -d '{"sbox":[0,1,2,3]}'
```
