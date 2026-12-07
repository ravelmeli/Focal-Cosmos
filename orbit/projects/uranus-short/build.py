import json
W, H = 1080, 1920
def sh(a, b, els, cam=None, **kw):
    d = {"start": a, "end": b, "els": els}
    if cam: d["cam"] = cam
    d.update(kw); return d
def r(a, t): return round(t - a, 2)
S = []
CR = "NASA/JPL · Voyager 2"
URA = {"kind": "uranus", "seed": 4}
BG = {"type": "planet", **URA, "x": 540, "y": 2150, "r": 900, "light": -1.6, "spin": .02}
SUN = {"type": "sun", "x": 90, "y": 1780, "r": 18}
# 1 hook 0-6.7
a, b = 0, 6.7
S.append(sh(a, b, [
  {"type": "planet", **URA, "x": 600, "y": 1500, "r": 640, "light": 2.6, "spin": .03}, SUN,
  {"type": "astronaut", "x": 300, "y": 950, "s": 150, "vx": 8, "vy": 16, "rot": .3},
  {"type": "title", "text": "URANUS", "sub": "QU'EST-CE QUI TE TUE EN PREMIER ?", "tx": 80, "ty": 330, "t0": .3, "dur": 2.2},
  {"type": "label", "text": "tu cherches où atterrir", "size": 46, "x": .5, "y": .17, "t0": 2.6, "dur": 2.0},
  {"type": "label", "text": "il n'y a pas de sol", "size": 46, "x": .5, "y": .24, "tone": "yellow", "t0": 4.6, "dur": 2.0}],
  {"zoomFrom": 1, "zoomTo": 1.08}))
# 2 geante 6.7-18.2
a, b = 6.7, 18.2
S.append(sh(a, b, [
  BG, SUN,
  {"type": "evidence", "src": "media/PIA18182.jpg", "credit": CR, "tag": "URANUS · VOYAGER 2 · 1986", "x": .5, "y": .27, "w": 600, "h": 600, "t0": r(a, 7.2), "dur": 10.6, "zoom": .05},
  {"type": "pill", "text": "GÉANTE DE GLACES · PAS DE SOL", "size": 36, "x": .06, "y": .52, "t0": r(a, 8.6)},
  {"type": "pill", "text": "HYDROGÈNE · HÉLIUM · MÉTHANE", "size": 36, "x": .06, "y": .6, "t0": r(a, 10.6)},
  {"type": "label", "text": "le bleu-vert, c'est le méthane", "size": 42, "x": .5, "y": .72, "tone": "yellow", "t0": r(a, 15.3), "dur": 2.6}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 3 froid 18.2-29.9
a, b = 18.2, 29.9
S.append(sh(a, b, [
  BG, SUN,
  {"type": "stamp", "text": "DANGER 1 · LE FROID", "tone": "red", "x": .5, "y": .1, "rot": -.05, "size": 80, "t0": .05, "dur": 3.0},
  {"type": "label", "text": "l'atmosphère la plus froide du système solaire", "size": 34, "x": .5, "y": .22, "t0": r(a, 20.5), "dur": 3.2},
  {"type": "counter", "label": "TEMPÉRATURE (ENV.)", "from": 0, "to": -220, "unit": "°C", "x": .06, "y": .34, "t0": r(a, 23.8), "t1": 1.6},
  {"type": "label", "text": "plus froide que Neptune, pourtant bien plus loin", "size": 32, "x": .5, "y": .5, "tone": "yellow", "t0": r(a, 26.0), "dur": 3.6}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 4 vents 29.9-39.7
a, b = 29.9, 39.7
S.append(sh(a, b, [
  BG, SUN,
  {"type": "stamp", "text": "DANGER 2 · LES VENTS", "tone": "red", "x": .5, "y": .1, "rot": -.05, "size": 78, "t0": .05, "dur": 2.6},
  {"type": "counter", "label": "VENTS (JUSQU'À)", "from": 0, "to": 250, "unit": "m/s", "x": .06, "y": .24, "t0": r(a, 33.2), "t1": 1.4},
  {"type": "counter", "label": "SOIT", "from": 0, "to": 900, "unit": "km/h", "x": .06, "y": .36, "t0": r(a, 35.4), "t1": 1.2},
  {"type": "label", "text": "aucun ouragan terrestre n'approche ça", "size": 36, "x": .5, "y": .5, "tone": "yellow", "t0": r(a, 37.3), "dur": 2.4}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 5 saisons 39.7-55.3
a, b = 39.7, 55.3
S.append(sh(a, b, [
  BG, SUN,
  {"type": "stamp", "text": "DANGER 3 · LES SAISONS", "tone": "red", "x": .5, "y": .1, "rot": -.05, "size": 70, "t0": .05, "dur": 3.0},
  {"type": "label", "text": "couchée sur le côté", "size": 46, "x": .5, "y": .22, "t0": r(a, 42.8), "dur": 2.4},
  {"type": "counter", "label": "INCLINAISON DE L'AXE (ENV.)", "from": 0, "to": 98, "unit": "°", "x": .06, "y": .32, "t0": r(a, 44.8), "t1": 1.4},
  {"type": "counter", "label": "UN TOUR DU SOLEIL", "from": 0, "to": 84, "unit": "ans", "x": .06, "y": .44, "t0": r(a, 47.4), "t1": 1.2},
  {"type": "label", "text": "des dizaines d'années de jour, puis de nuit", "size": 34, "x": .5, "y": .58, "tone": "yellow", "t0": r(a, 50.3), "dur": 4.4}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 6 voyager 55.3-63.9
a, b = 55.3, 63.9
S.append(sh(a, b, [
  BG, SUN,
  {"type": "evidence", "src": "media/PIA01535.jpg", "credit": CR + " (image traitée)", "tag": "URANUS · COULEURS RENFORCÉES · VOYAGER 2", "x": .5, "y": .26, "w": 560, "h": 585, "t0": r(a, 55.8), "dur": 7.6, "zoom": .05},
  {"type": "pill", "text": "UN SEUL VAISSEAU : VOYAGER 2", "size": 36, "x": .06, "y": .5, "t0": r(a, 57.7)},
  {"type": "big", "text": "24 JANV. 1986", "size": 96, "x": .5, "y": .6, "tone": "yellow", "t0": r(a, 59.9), "dur": 2.6},
  {"type": "label", "text": "il y a quarante ans", "size": 44, "x": .5, "y": .68, "t0": r(a, 62.4), "dur": 1.5}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 7 verdict 63.9-73.9
a, b = 63.9, 73.9
S.append(sh(a, b, [
  BG, SUN,
  {"type": "big", "text": "VERDICT", "size": 120, "x": .5, "y": .12, "tone": "yellow", "t0": .1, "dur": 2.0},
  {"type": "stamp", "text": "LE FROID", "tone": "red", "x": .5, "y": .26, "rot": -.06, "size": 110, "t0": r(a, 66.1), "dur": 2.6},
  {"type": "label", "text": "avant même que tu comprennes", "size": 44, "x": .5, "y": .38, "t0": r(a, 66.7), "dur": 2.0},
  {"type": "label", "text": "et si tu survis : tu tombes", "size": 46, "x": .5, "y": .46, "tone": "yellow", "t0": r(a, 68.7), "dur": 2.4},
  {"type": "label", "text": "vers des couches de plus en plus denses", "size": 36, "x": .5, "y": .54, "t0": r(a, 71.0), "dur": 2.8}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 8 fin 73.9-82.56
a, b = 73.9, 82.56
S.append(sh(a, b, [
  {"type": "planet", **URA, "x": 600, "y": 1500, "r": 640, "light": 2.6, "spin": .03}, SUN,
  {"type": "label", "text": "ce qu'il faut retenir", "size": 52, "x": .5, "y": .1, "tone": "yellow", "t0": r(a, 74.0), "dur": 1.5},
  {"type": "big", "text": "SANS SOL", "size": 96, "x": .5, "y": .2, "tone": "yellow", "t0": r(a, 74.9), "dur": 1.8},
  {"type": "big", "text": "COUCHÉE", "size": 96, "x": .5, "y": .3, "tone": "yellow", "t0": r(a, 76.2), "dur": 1.6},
  {"type": "big", "text": "VUE UNE FOIS", "size": 96, "x": .5, "y": .4, "tone": "yellow", "t0": r(a, 77.6), "dur": 1.5},
  {"type": "big", "text": "ABONNE-TOI", "size": 150, "x": .5, "y": .52, "tone": "red", "t0": r(a, 80.9)}],
  {"zoomFrom": 1.1, "zoomTo": 1.0}, trans="fade"))
json.dump({"width": W, "height": H, "fps": 30, "k": 1, "shots": S}, open("scene.json", "w"), indent=1, ensure_ascii=False)
print(len(S), "shots, ends", S[-1]["end"])
for i in range(1, len(S)): assert abs(S[i]["start"] - S[i-1]["end"]) < .02, i
