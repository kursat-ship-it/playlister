import json, sys, urllib.request, urllib.parse, time
def g(u):
    for i in range(3):
        try: return json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent":"Mozilla/5.0"}), timeout=10))
        except Exception: time.sleep(2)
for name in sys.argv[1:]:
    hits = (g("https://api.deezer.com/search/artist?q="+urllib.parse.quote(name)) or {}).get("data") or []
    if not hits: print(f"{name} -> not found on Deezer"); continue
    a = hits[0]
    t = g(f"https://api.deezer.com/artist/{a['id']}/top?limit=12")["data"]
    print(f"{name} -> {a['name']} ({a['nb_fan']}):", " | ".join(x["title_short"] for x in t))
