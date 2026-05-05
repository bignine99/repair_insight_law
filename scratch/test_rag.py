import urllib.request
import json

data = json.dumps({"query": "test"}).encode("utf-8")
req = urllib.request.Request(
    "http://localhost:8501/api/ask",
    data=data,
    headers={"Content-Type": "application/json"}
)
resp = urllib.request.urlopen(req, timeout=30)
result = json.loads(resp.read().decode("utf-8"))
print("answer:", result.get("answer", "")[:200])
print("sources:", len(result.get("sources", [])))
print("stats:", result.get("search_stats", {}))
