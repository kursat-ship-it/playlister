from seeds_lib import *
from concurrent.futures import ThreadPoolExecutor as TPE
EX = {
"lOyqpBGOwhw": [("Altın Gün","Tatlı Dile Güler Yüze"),("Altın Gün","Rakıya Su Katamam"),("BaBa ZuLa","Hayvan Gibi"),("Mercan Dede","Ab-ı Hayat"),("Gaye Su Akyol","İstikrarlı Hayal Hakikattir"),("Derya Yıldırım & Grup Şimşek","Cool Heart"),("Islandman","Turkish Tea"),("Mehmet Aslan","Ghazal"),("Kalabalık","Ceviz"),("Hraach","Mamushka"),("Armen Miran","Lullaby"),("Selda Bağcan","Ince Ince"),("Anadol","Uzun Yollar"),("Islandman","Mazhar"),("Oceanvs Orientalis","Gaia"),("Erkin Koray","Cemalim")],
"B2QZDo0xue4": [("Mad Professor","Beyond The Realms Of Dub"),("Scientist","The Mummy's Shroud"),("Thievery Corporation","The Heart's A Lonely Hunter"),("Dub Syndicate","Hey Ho"),("King Tubby","Dub Fi Gwan")],
"Ywq2vN4jiro": [("Ott","Adrift In The Sargasso Sea"),("Bluetech","Enter The Lovely"),("Twilight Circus Dub Sound System","Dub Plate"),("Scientist","Dance Of The Vampires"),("Banco de Gaia","Glove Puppet")],
"I8Tn_qH2STE": [("The Upsetters","Return Of Django"),("Kruder & Dorfmeister","Bug Powder Dust"),("Mad Professor","Kunta Kinte Dub"),("Dub Syndicate","Ravi Shankar")],
"T_cVvLRcUy4": [("Desert Dwellers","Bhakti Blues"),("Beats Antique","Beauty Beast"),("Ayla Nereo","Ghost"),("Dirtwire","Ring of the Rise")],
}
res = {}
for k, v in EX.items():
    with TPE(6) as ex: r = list(ex.map(lambda x: verify(*x), v))
    res[k] = [(a+" - "+t, (x["artist"]+" - "+x["title_short"]) if x else None) for (a,t),x in zip(v,r)]
    print(k); [print("  ", q, "=>", z) for q,z in res[k]]
json.dump(cache, open(CACHE,"w")); json.dump(res, open("seeds_extra.json","w"), ensure_ascii=False, indent=1)
