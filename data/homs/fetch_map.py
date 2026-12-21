import json,sys,time,urllib.request,urllib.parse
S,W,N,E=34.702,36.699,34.739,36.720
q=f'[out:json][timeout:90];(way["highway"]({S},{W},{N},{E});way["building"]({S},{W},{N},{E}););out tags geom;'
def get(u,d=None):
    r=urllib.request.Request(u,d,{"User-Agent":"homs-game/2.0 (github actions)","Accept":"application/json"})
    return json.load(urllib.request.urlopen(r,timeout=100))["elements"]
els=[]
for u in ["https://overpass-api.de/api/interpreter","https://overpass.private.coffee/api/interpreter","https://maps.mail.ru/osm/tools/overpass/api/interpreter"]:
    try:
        els=get(u,urllib.parse.urlencode({"data":q}).encode())
        if els: break
    except Exception as e: print(u,e)
if not els:  # official OSM API, in small tiles
    try:
        nodes,ways={},{}
        for i in range(6):
            a=S+(N-S)*i/6; b=S+(N-S)*(i+1)/6
            for e in get(f"https://api.openstreetmap.org/api/0.6/map.json?bbox={W},{a},{E},{b}"):
                if e["type"]=="node": nodes[e["id"]]=e
                elif e["type"]=="way": ways[e["id"]]=e
            time.sleep(1)
        for w in ways.values():
            w["geometry"]=[nodes[n] for n in w["nodes"] if n in nodes]; els.append(w)
    except Exception as e: print("osm api",e)
els=[e for e in els if e.get("tags") and ("highway" in e["tags"] or "building" in e["tags"])]
print("ways:",len(els))
json.dump({"elements":[{"tags":e["tags"],"geometry":[{"lat":g["lat"],"lon":g["lon"]} for g in e["geometry"]]} for e in els]},open(sys.argv[1]+"/map.json","w"))
