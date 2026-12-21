# Builds site/map.json from the project's real Homs GeoJSON (OpenStreetMap, ODbL).
# usage: python3 build_map.py <site_dir> <Homs_Map_Combined_Final.zip>
import json,sys,zipfile
with zipfile.ZipFile(sys.argv[2]) as z:
    features=json.loads(z.read("Homs_Map_Combined.geojson"))["features"]
S,W,N,E=34.66,36.63,34.80,36.81  # clips rivers that run far outside the city
KEYS=("highway","building","waterway","landuse","leisure","natural","place")
els=[]
for f in features:
    p=f["properties"];g=f["geometry"];kind=g["type"];c=g["coordinates"]
    tags={k:p[k] for k in KEYS+("height","building:levels","name","name:ar","oneway") if k in p}
    if not any(k in tags for k in KEYS): continue
    if kind=="Point":
        if "place" not in tags: continue
        parts=[[c]]
    elif kind=="LineString": parts=[c]
    elif kind=="Polygon": parts=[c[0]]
    elif kind=="MultiLineString": parts=c
    else: continue
    for part in parts:
        pts=[{"lat":y,"lon":x} for x,y,*_ in part if S<=y<=N and W<=x<=E]
        if pts: els.append({"tags":tags,"geometry":pts})
assert any("highway" in e["tags"] for e in els),"no roads in GeoJSON"
json.dump({"elements":els},open(sys.argv[1]+"/map.json","w",encoding="utf-8"),ensure_ascii=False,separators=(",",":"))
print("elements:",len(els))
