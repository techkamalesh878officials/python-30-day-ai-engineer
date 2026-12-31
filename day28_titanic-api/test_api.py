import json
from urllib.error import HTTPError
from urllib.request import Request, urlopen

BASE = "http://127.0.0.1:8000"

def request_json(url, method="GET", data=None):
    body = json.dumps(data).encode("utf-8") if data is not None else None
    request = Request(url, data=body, method=method)
    if body is not None:
        request.add_header("Content-Type", "application/json")

    try:
        with urlopen(request, timeout=10) as response:
            return response.status, json.loads(response.read().decode("utf-8"))
    except HTTPError as error:
        return error.code, json.loads(error.read().decode("utf-8"))

woman={"pclass": 1, "sex": "female","age": 25, "sibsp": 0,"parch": 0, "fare": 80,"embarked": "S"}
man ={"pclass": 3,"sex": "male", "age": 30,"sibsp": 0, "parch": 0,"fare": 7.25, "embarked": "S"}
bad={**woman,"pclass": 7}  # it raises "literal_error" because there is no 7th class ,so the API must reject it

health = request_json(f"{BASE}/health")
print("GET /health ->", health)

for name, passenger in [("woman, 1st class", woman), ("man, 3rd class", man), ("pclass = 7", bad)]:
    status, result = request_json(f"{BASE}/predict", method="POST", data=passenger)
    print(f"{name:<18} -> {status} {result}")
