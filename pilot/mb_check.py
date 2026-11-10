import json, urllib.request, urllib.parse, time, re
L = [("Dubtribe Sound System","Sunshine's Theme"),("Fugitive Elf","Creepy Place"),("April Nine","At Moon"),("The Groove Corporation","Peace Time"),("Megablast","Loungin"),("Bitstream Dream","Labyrinth In Darkness"),("Projections","Backbone"),("Caia","Mr. Gone"),("Statik Sound System","Set Me Free"),("Rockers Hi-Fi","Sunshine Of Your Love"),("South","Dub Remedies"),("Chief Xcel","One Of A Kind"),("Blend","Innerghazal"),("Mindspore","Not Built For Speed"),("Fugitive Elf","Cargo"),("UNKLE","Coffeehouse Conversation"),("Dubtribe","Sunshine")]
out = {}
for a, t in L:
    q = f'recording:"{t}" AND artist:"{a}"'
    u = "https://musicbrainz.org/ws/2/recording?fmt=json&limit=5&query=" + urllib.parse.quote(q)
    try: d = json.load(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent":"playlister-pilot/0.1 (research)"}), timeout=15))
    except Exception as e: d = {"recordings": []}; print("ERR", e)
    hits = [(r["title"], r["artist-credit"][0]["name"], (r.get("releases") or [{}])[0].get("title"), r.get("score")) for r in d.get("recordings", []) if r.get("score",0) >= 80]
    out[f"{a} - {t}"] = hits; print(a, "-", t, "=>", hits[:2]); time.sleep(1.2)
json.dump(out, open("data/seven_mb.json","w"), ensure_ascii=False, indent=1)
