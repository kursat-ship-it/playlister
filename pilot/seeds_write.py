import json
d = json.load(open("seeds_verified.json"))
ADD = {
"lOyqpBGOwhw": ["Altın Gün - Tatlı Dile Güler Yüze","Mercan Dede - Ab-ı Hayat","Gaye Su Akyol - Bir Yaralı Kuştum","Baba Zula - Bir Sana Bir De Bana","Derya Yıldırım & Grup Şimşek - Misket","Mehmet Aslan - Alysha"],
"B2QZDo0xue4": ["Mad Professor - Beyond The Realms Of Dub","Scientist - The Mummy's Shroud","Dub Syndicate - Hey Ho"],
"Ywq2vN4jiro": ["Banco de Gaia - Glove Puppet","Shpongle - Dorset Perception","BLUETECH - Mother Water"],
"I8Tn_qH2STE": ["Dub Syndicate - Ravi Shankar","Kruder & Dorfmeister - Shakatakadoodub"],
"T_cVvLRcUy4": ["Desert Dwellers - Sunrise at Sindhu","Beats Antique - Beauty Beats"],
}
SEVEN_TRACKS = [  # video order; Deezer (D) or MusicBrainz (MB) verified spelling
"Neroche - Moontide Theory [Hugo Kant Edit]","Dubtribe Sound System - Sunshine's Theme [Sunshine's Remix]","Hardfloor - Dubdope",
"Fugitive Elf - Creepy Place","April Nine - At Moon","The Groove Corporation - Peace Time","Megablast feat. Ras Guru - Loungin",
"Bitstream Dream - Labyrinth in Darkness","Alex Cortiz - Cosmic Cowboy","Tango - Spellbound","Half Dub Theory - Before I","Caia - Mr. Gone",
"Projections - Backbone","Statik Sound System - Set Me Free","Rockers Hi-Fi & Ella Fitzgerald - Sunshine of Your Love","South - Dub Remedies",
"Half Dub Theory - Breakin News","Blend - Innerghazal","Fugitive Elf - Cargo / Sweet Melody","Half Dub Theory - Half Dub Suicidal",
"UNKLE - Coffeehouse Conversation (Plaid Remix)"]
TR = {"Dark trip hop / Gorillaz Demon Days vibe":"Dark trip hop / Gorillaz Demon Days havası",
 "Dark / noir jazz trip hop":"Dark / noir jazz trip hop","Trip hop reggae / dub / 420 chill":"Trip hop reggae / dub / 420 chill",
 "Folktronica / organic downtempo":"Folktronica / organik downtempo"}
lines = []; cur = None; n = 0
for l in d["lists"]:
    if l["id"] == "dmwLa3Pn42A": continue
    if l["cluster"] != cur:
        cur = l["cluster"]; lines += ["", f"=== {TR.get(cur, cur)} ===", ""]
    tr = (l["tracks"] + [t for t in ADD.get(l["id"], []) if t not in l["tracks"]])[:15]; n += len(tr)
    lines += [f"{l['title']} (https://www.youtube.com/watch?v={l['id']})", *tr, ""]
lines += ["=== Bonus: Seven Beats (gerçek tracklist) ===", "", "Strictly TRIPHOP • Best of TRIPPY & Dub Groove 2026 | Seven Beats Music (https://www.youtube.com/watch?v=dmwLa3Pn42A)", *SEVEN_TRACKS, ""]
open("playlist_seeds.md","w").write("\n".join(lines).lstrip()+"\n")
print(n, len(SEVEN_TRACKS)); print(sorted(set(x['cluster'] for x in d['lists'])))
