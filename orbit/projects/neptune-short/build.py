import json
W, H = 1080, 1920
NEP = {"kind": "neptune", "seed": 4}
def sh(a, b, els, cam=None, **kw):
    d = {"start": a, "end": b, "els": els}
    if cam: d["cam"] = cam
    d.update(kw); return d
def r(a, t): return round(t - a, 2)
S = []
CR = "NASA/JPL · Voyager 2"
# 1 hook
a, b = 0, 7.6
S.append(sh(a, b, [
  {"type": "planet", **NEP, "x": 600, "y": 1500, "r": 640, "light": 2.6, "spin": .03},
  {"type": "astronaut", "x": 300, "y": 900, "s": 150, "vx": 8, "vy": 16, "rot": .3},
  {"type": "title", "text": "NEPTUNE", "sub": "QU'EST-CE QUI TE TUE EN PREMIER ?", "tx": 80, "ty": 330, "t0": .3, "dur": 2.0},
  {"type": "stamp", "text": "PAS DE SOL", "tone": "red", "x": .5, "y": .3, "rot": -.07, "size": 120, "t0": 2.6, "dur": 2.0},
  {"type": "label", "text": "les vents les plus violents du système solaire", "size": 40, "x": .5, "y": .42, "tone": "yellow", "t0": r(a, 3.2), "dur": 2.6}],
  {"zoomFrom": 1, "zoomTo": 1.08}))
# 2 intro
a, b = 7.6, 16.9
S.append(sh(a, b, [
  {"type": "planet", **NEP, "x": 540, "y": 2050, "r": 900, "light": -1.6, "spin": .02},
  {"type": "evidence", "src": "media/PIA02210.jpg", "credit": CR, "tag": "NEPTUNE · VOYAGER 2", "x": .5, "y": .3, "w": 760, "h": 760, "t0": .6, "dur": 8.2, "zoom": .05},
  {"type": "label", "text": "la planète la plus lointaine du Soleil", "size": 42, "x": .5, "y": .58, "t0": r(a, 8.0), "dur": 3.0},
  {"type": "label", "text": "géante de gaz et de glace", "size": 46, "x": .5, "y": .64, "tone": "yellow", "t0": r(a, 10.4), "dur": 2.4},
  {"type": "label", "text": "tu tomberais, tout simplement", "size": 48, "x": .5, "y": .7, "t0": r(a, 13.8), "dur": 2.6}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 3 vent
a, b = 16.9, 30.6
S.append(sh(a, b, [
  {"type": "planet", **NEP, "x": 540, "y": 2050, "r": 900, "light": -1.6, "spin": .02},
  {"type": "astronaut", "x": 800, "y": 1100, "s": 150, "vx": -22, "vy": 4, "rot": .5},
  {"type": "stamp", "text": "DANGER 1 · LE VENT", "tone": "red", "x": .5, "y": .12, "rot": -.05, "size": 80, "t0": .05, "dur": 3.0},
  {"type": "counter", "label": "VENTS (NASA)", "from": 0, "to": 1300, "unit": "km/h +", "x": .06, "y": .26, "t0": r(a, 20.2), "t1": 2.2},
  {"type": "counter", "label": "SELON D'AUTRES SOURCES", "from": 0, "to": 2000, "unit": "km/h +", "x": .06, "y": .36, "t0": r(a, 25.6), "t1": 1.6},
  {"type": "label", "text": "aucun ouragan terrestre ne s'en approche", "size": 38, "x": .5, "y": .5, "tone": "yellow", "t0": r(a, 27.4), "dur": 2.8}],
  {"zoomFrom": 1.0, "zoomTo": 1.06}))
# 4 froid
a, b = 30.6, 42.3
S.append(sh(a, b, [
  {"type": "planet", **NEP, "x": 540, "y": 2050, "r": 900, "light": -1.6, "spin": .02},
  {"type": "stamp", "text": "DANGER 2 · LE FROID", "tone": "red", "x": .5, "y": .12, "rot": -.05, "size": 80, "t0": .05, "dur": 3.0},
  {"type": "pill", "text": "TEMPÉRATURE EFFECTIVE (BRITANNICA)", "size": 38, "x": .06, "y": .26, "t0": r(a, 33.0)},
  {"type": "counter", "label": "TEMPÉRATURE", "from": 0, "to": -214, "unit": "°C env.", "x": .06, "y": .34, "t0": r(a, 35.6), "t1": 1.8},
  {"type": "label", "text": "plus haut : encore plus bas", "size": 44, "x": .5, "y": .5, "tone": "yellow", "t0": r(a, 38.9), "dur": 2.6}],
  {"zoomFrom": 1.0, "zoomTo": 1.06}))
# 5 tempetes
a, b = 42.3, 56.0
S.append(sh(a, b, [
  {"type": "planet", **NEP, "x": 540, "y": 2050, "r": 900, "light": -1.6, "spin": .02},
  {"type": "stamp", "text": "DANGER 3 · LES TEMPÊTES", "tone": "red", "x": .5, "y": .08, "rot": -.05, "size": 64, "t0": .05, "dur": 2.4},
  {"type": "big", "text": "1989", "size": 110, "x": .5, "y": .17, "tone": "yellow", "t0": r(a, 44.6), "dur": 3.0},
  {"type": "evidence", "src": "media/PIA00052.jpg", "credit": CR, "tag": "NEPTUNE · GRANDE TACHE SOMBRE · VOYAGER 2", "x": .5, "y": .43, "w": 640, "h": 779, "t0": r(a, 45.6), "dur": 10.3, "zoom": .05},
  {"type": "counter", "label": "LARGEUR DE LA TEMPÊTE", "from": 0, "to": 13000, "unit": "km env.", "x": .06, "y": .73, "t0": r(a, 47.5), "t1": 1.6},
  {"type": "stamp", "text": "DISPARUE EN 1994", "tone": "yellow", "x": .5, "y": .85, "rot": -.05, "size": 70, "t0": r(a, 53.6), "dur": 2.4},
  {"type": "label", "text": "(vu par Hubble)", "size": 36, "x": .5, "y": .91, "t0": r(a, 54.2), "dur": 1.8}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 6 Triton
a, b = 56.0, 65.5
S.append(sh(a, b, [
  {"type": "planet", **NEP, "x": 540, "y": 2050, "r": 900, "light": -1.6, "spin": .02},
  {"type": "evidence", "src": "media/PIA01994.jpg", "credit": CR, "tag": "TRITON · VOYAGER 2", "x": .5, "y": .3, "w": 760, "h": 760, "t0": .3, "dur": 9.1, "zoom": .05},
  {"type": "label", "text": "tourne à l'envers de la planète", "size": 42, "x": .5, "y": .58, "t0": r(a, 56.4), "dur": 3.4},
  {"type": "label", "text": "des geysers d'azote", "size": 48, "x": .5, "y": .64, "tone": "yellow", "t0": r(a, 60.4), "dur": 2.4},
  {"type": "counter", "label": "SURFACE", "from": 0, "to": -235, "unit": "°C env.", "x": .06, "y": .72, "t0": r(a, 62.2), "t1": 1.6}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 7 verdict
a, b = 65.5, 74.2
S.append(sh(a, b, [
  {"type": "planet", **NEP, "x": 540, "y": 2050, "r": 900, "light": -1.6, "spin": .02},
  {"type": "astronaut", "x": 800, "y": 1100, "s": 150, "vx": -22, "vy": 4, "rot": .5},
  {"type": "big", "text": "VERDICT", "size": 120, "x": .5, "y": .14, "tone": "yellow", "t0": .1, "dur": 2.4},
  {"type": "stamp", "text": "LE VENT", "tone": "red", "x": .5, "y": .3, "rot": -.06, "size": 130, "t0": r(a, 68.4), "dur": 3.4},
  {"type": "label", "text": "bien avant le froid", "size": 48, "x": .5, "y": .44, "t0": r(a, 69.6), "dur": 2.2},
  {"type": "label", "text": "nulle part où s'abriter", "size": 48, "x": .5, "y": .5, "tone": "yellow", "t0": r(a, 71.2), "dur": 2.2}],
  {"zoomFrom": 1.0, "zoomTo": 1.06}))
# 8 fin
a, b = 74.2, 81.46
S.append(sh(a, b, [
  {"type": "planet", **NEP, "x": 600, "y": 1500, "r": 640, "light": 2.6, "spin": .03},
  {"type": "astronaut", "x": 300, "y": 900, "s": 150, "vx": 8, "vy": 16, "rot": .3},
  {"type": "label", "text": "sur Neptune", "size": 50, "x": .5, "y": .12, "t0": r(a, 74.3), "dur": 1.6},
  {"type": "big", "text": "LA TEMPÉRATURE", "size": 100, "x": .5, "y": .2, "tone": "yellow", "t0": r(a, 74.9), "dur": 2.6},
  {"type": "label", "text": "n'est jamais le seul tueur", "size": 48, "x": .5, "y": .28, "t0": r(a, 75.6), "dur": 2.0},
  {"type": "big", "text": "ABONNE-TOI", "size": 150, "x": .5, "y": .4, "tone": "red", "t0": r(a, 78.3)}],
  {"zoomFrom": 1.1, "zoomTo": 1.0}, trans="fade"))
json.dump({"width": W, "height": H, "fps": 30, "k": 1, "shots": S}, open("scene.json", "w"), indent=1, ensure_ascii=False)
print(len(S), "shots, ends", S[-1]["end"])
for i in range(1, len(S)): assert abs(S[i]["start"] - S[i-1]["end"]) < .02, i
