import json
W, H = 1080, 1920
def sh(a, b, els, cam=None, **kw):
    d = {"start": a, "end": b, "els": els}
    if cam: d["cam"] = cam
    d.update(kw); return d
def r(a, t): return round(t - a, 2)
S = []
CR = "NASA/JPL · Voyager 2"
TI = {"kind": "neptune", "seed": 5}
BG = {"type": "planet", **TI, "x": 540, "y": 2250, "r": 700, "light": -1.6, "spin": .02}
SUN = {"type": "sun", "x": 90, "y": 1780, "r": 14}
Z = {"zoomFrom": 1.0, "zoomTo": 1.05}
a, b = 0, 7.6
S.append(sh(a, b, [
  {"type": "planet", **TI, "x": 600, "y": 1500, "r": 640, "light": 2.6, "spin": .03}, SUN,
  {"type": "astronaut", "x": 300, "y": 950, "s": 150, "vx": 8, "vy": 16, "rot": .3},
  {"type": "title", "text": "TRITON", "sub": "QU'EST-CE QUI TE TUE EN PREMIER ?", "tx": 80, "ty": 330, "t0": .3, "dur": 2.2},
  {"type": "label", "text": "la lune de Neptune qui tourne à l'envers", "size": 34, "x": .5, "y": .17, "t0": 3.0, "dur": 4.0}],
  {"zoomFrom": 1, "zoomTo": 1.08}))
a, b = 7.6, 17.1
S.append(sh(a, b, [BG, SUN,
  {"type": "evidence", "src": "media/PIA00317.jpg", "credit": CR, "tag": "TRITON · MOSAÏQUE COULEUR · 1989", "x": .5, "y": .22, "w": 860, "h": 668, "t0": .4, "dur": 8.7, "zoom": .04},
  {"type": "pill", "text": "ORBITE RÉTROGRADE", "size": 38, "x": .06, "y": .42, "t0": r(a, 9.6)},
  {"type": "label", "text": "probablement capturée dans la ceinture de Kuiper", "size": 30, "x": .5, "y": .52, "tone": "yellow", "t0": r(a, 12.4), "dur": 4.4}], Z))
a, b = 17.1, 27.8
S.append(sh(a, b, [BG, SUN,
  {"type": "stamp", "text": "DANGER 1 · LE FROID", "tone": "red", "x": .5, "y": .1, "rot": -.05, "size": 78, "t0": .3, "dur": 2.6},
  {"type": "counter", "label": "SURFACE (ENV.)", "from": 0, "to": -235, "unit": "°C", "x": .06, "y": .26, "t0": r(a, 19.4), "t1": 1.8},
  {"type": "label", "text": "l'un des endroits les plus froids connus", "size": 34, "x": .5, "y": .4, "t0": r(a, 22.0), "dur": 2.6},
  {"type": "label", "text": "ici, l'azote gèle", "size": 48, "x": .5, "y": .48, "tone": "yellow", "t0": r(a, 25.0), "dur": 2.6}], Z))
a, b = 27.8, 40.2
S.append(sh(a, b, [BG, SUN,
  {"type": "stamp", "text": "DANGER 2 · L'AIR", "tone": "red", "x": .5, "y": .1, "rot": -.05, "size": 78, "t0": .3, "dur": 2.6},
  {"type": "counter", "label": "AZOTE", "from": 0, "to": 99, "unit": "% et plus", "x": .06, "y": .26, "t0": r(a, 30.0), "t1": 1.4},
  {"type": "counter", "label": "PRESSION EN 1989 (ENV.)", "from": 0, "to": 14, "unit": "microbars", "x": .06, "y": .38, "t0": r(a, 32.6), "t1": 1.4},
  {"type": "big", "text": "70 000 FOIS MOINS", "size": 84, "x": .5, "y": .52, "tone": "yellow", "t0": r(a, 35.6), "dur": 2.6},
  {"type": "label", "text": "que sur Terre", "size": 44, "x": .5, "y": .58, "t0": r(a, 37.4), "dur": 2.4}], Z))
a, b = 40.2, 51.5
S.append(sh(a, b, [BG, SUN,
  {"type": "stamp", "text": "DANGER 3 · LES GEYSERS", "tone": "red", "x": .5, "y": .07, "rot": -.05, "size": 70, "t0": .3, "dur": 2.6},
  {"type": "evidence", "src": "media/PIA01538.jpg", "credit": CR, "tag": "TRITON · SURFACE · VOYAGER 2 · 1989", "x": .5, "y": .27, "w": 600, "h": 606, "t0": r(a, 41.0), "dur": 10.0, "zoom": .04},
  {"type": "big", "text": "25 AOÛT 1989", "size": 80, "x": .5, "y": .54, "tone": "yellow", "t0": r(a, 43.4), "dur": 3.0},
  {"type": "counter", "label": "PANACHES (1 SOURCE)", "from": 0, "to": 8, "unit": "km", "x": .06, "y": .62, "t0": r(a, 47.0), "t1": 1.4}], Z))
a, b = 51.5, 58.7
S.append(sh(a, b, [BG, SUN,
  {"type": "label", "text": "une seule sonde est passée", "size": 46, "x": .5, "y": .1, "t0": r(a, 51.8), "dur": 2.6},
  {"type": "pill", "text": "VOYAGER 2 · 1989", "size": 38, "x": .06, "y": .2, "t0": r(a, 54.2)},
  {"type": "counter", "label": "DEPUIS (ENV.)", "from": 0, "to": 37, "unit": "ans", "x": .06, "y": .32, "t0": r(a, 55.4), "t1": 1.2}], Z))
a, b = 58.7, 64.8
S.append(sh(a, b, [BG, SUN,
  {"type": "label", "text": "qu'est-ce qui te tue en premier ?", "size": 42, "x": .5, "y": .1, "t0": r(a, 58.9), "dur": 2.4},
  {"type": "big", "text": "VERDICT", "size": 110, "x": .5, "y": .28, "tone": "yellow", "t0": r(a, 61.0), "dur": 3.6},
  {"type": "stamp", "text": "LE FROID", "tone": "red", "x": .5, "y": .4, "rot": -.06, "size": 110, "t0": r(a, 62.2), "dur": 2.4}], Z))
a, b = 64.8, 70.8
S.append(sh(a, b, [BG, SUN,
  {"type": "stamp", "text": "À VÉRIFIER", "tone": "yellow", "x": .5, "y": .1, "rot": -.05, "size": 90, "t0": r(a, 65.0), "dur": 3.0},
  {"type": "label", "text": "température variable depuis 1989", "size": 36, "x": .5, "y": .24, "t0": r(a, 66.4), "dur": 2.4},
  {"type": "label", "text": "hauteur des panaches : une seule source", "size": 34, "x": .5, "y": .32, "tone": "yellow", "t0": r(a, 68.6), "dur": 2.0}], Z))
a, b = 70.8, 80.03
S.append(sh(a, b, [
  {"type": "planet", **TI, "x": 600, "y": 1500, "r": 640, "light": 2.6, "spin": .03}, SUN,
  {"type": "label", "text": "ce qu'il faut retenir", "size": 52, "x": .5, "y": .1, "tone": "yellow", "t0": r(a, 70.9), "dur": 1.8},
  {"type": "big", "text": "CAPTURÉE, GELÉE", "size": 84, "x": .5, "y": .2, "tone": "yellow", "t0": r(a, 72.2), "dur": 2.8},
  {"type": "big", "text": "ET ENCORE INCONNUE", "size": 64, "x": .5, "y": .28, "tone": "yellow", "t0": r(a, 74.0), "dur": 2.2},
  {"type": "big", "text": "ABONNE-TOI", "size": 150, "x": .5, "y": .44, "tone": "red", "t0": r(a, 76.6)}],
  {"zoomFrom": 1.1, "zoomTo": 1.0}, trans="fade"))
json.dump({"width": W, "height": H, "fps": 30, "k": 1, "shots": S}, open("scene.json", "w"), indent=1, ensure_ascii=False)
print(len(S), "shots, ends", S[-1]["end"])
for i in range(1, len(S)): assert abs(S[i]["start"] - S[i-1]["end"]) < .02, i
