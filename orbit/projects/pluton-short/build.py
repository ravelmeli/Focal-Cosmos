import json
W, H = 1080, 1920
PLU = {"kind": "moon", "seed": 7}
def sh(a, b, els, cam=None, **kw):
    d = {"start": a, "end": b, "els": els}
    if cam: d["cam"] = cam
    d.update(kw); return d
def r(a, t): return round(t - a, 2)
S = []
CR = "NASA/JHUAPL/SwRI · New Horizons"
BG = {"type": "planet", **PLU, "x": 540, "y": 2150, "r": 900, "light": -1.6, "spin": .02}
SUN = {"type": "sun", "x": 90, "y": 1780, "r": 18}
# 1 hook 0-8.4
a, b = 0, 8.4
S.append(sh(a, b, [
  {"type": "planet", **PLU, "x": 600, "y": 1500, "r": 640, "light": 2.6, "spin": .03}, SUN,
  {"type": "astronaut", "x": 300, "y": 950, "s": 150, "vx": 8, "vy": 16, "rot": .3},
  {"type": "title", "text": "PLUTON", "sub": "QU'EST-CE QUI TE TUE EN PREMIER ?", "tx": 80, "ty": 330, "t0": .3, "dur": 2.2},
  {"type": "label", "text": "une plaine de glace sans cratères", "size": 46, "x": .5, "y": .17, "t0": 2.6, "dur": 3.4},
  {"type": "label", "text": "au bout du système solaire", "size": 46, "x": .5, "y": .24, "tone": "yellow", "t0": 4.4, "dur": 3.4}],
  {"zoomFrom": 1, "zoomTo": 1.08}))
# 2 New Horizons 8.4-18.5
a, b = 8.4, 18.5
S.append(sh(a, b, [
  BG, SUN,
  {"type": "evidence", "src": "media/PIA20202.jpg", "credit": CR, "tag": "PLUTON · NEW HORIZONS · 2015", "x": .5, "y": .24, "w": 940, "h": 529, "t0": r(a, 9.4), "dur": 9.0, "zoom": .05},
  {"type": "label", "text": "un seul vaisseau est allé la voir de près", "size": 38, "x": .5, "y": .5, "t0": r(a, 9.6), "dur": 3.6},
  {"type": "big", "text": "14 JUILLET 2015", "size": 92, "x": .5, "y": .6, "tone": "yellow", "t0": r(a, 13.6), "dur": 3.2},
  {"type": "label", "text": "il a changé ce qu'on croyait savoir", "size": 40, "x": .5, "y": .68, "t0": r(a, 15.4), "dur": 3.0}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 3 froid 18.5-31.3
a, b = 18.5, 31.3
S.append(sh(a, b, [
  BG, SUN,
  {"type": "stamp", "text": "DANGER 1 · LE FROID", "tone": "red", "x": .5, "y": .1, "rot": -.05, "size": 80, "t0": .05, "dur": 3.0},
  {"type": "counter", "label": "SURFACE (SELON LES SOURCES)", "from": 0, "to": -230, "unit": "°C env.", "x": .06, "y": .24, "t0": r(a, 20.9), "t1": 2.0},
  {"type": "label", "text": "les chiffres varient d'une mesure à l'autre", "size": 36, "x": .5, "y": .38, "t0": r(a, 24.6), "dur": 2.8},
  {"type": "big", "text": "L'AZOTE GÈLE", "size": 110, "x": .5, "y": .5, "tone": "yellow", "t0": r(a, 27.3), "dur": 3.4}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 4 air 31.3-46.3
a, b = 31.3, 46.3
S.append(sh(a, b, [
  BG, SUN,
  {"type": "stamp", "text": "DANGER 2 · L'AIR", "tone": "red", "x": .5, "y": .07, "rot": -.05, "size": 80, "t0": .05, "dur": 2.4},
  {"type": "evidence", "src": "media/PIA19931.jpg", "credit": CR, "tag": "PLUTON · BRUME ATMOSPHÉRIQUE · NEW HORIZONS", "x": .5, "y": .27, "w": 640, "h": 549, "t0": r(a, 32.4), "dur": 12.0, "zoom": .04},
  {"type": "pill", "text": "ATMOSPHÈRE : AZOTE ET MÉTHANE", "size": 36, "x": .06, "y": .52, "t0": r(a, 33.6)},
  {"type": "counter", "label": "PRESSION AU SOL (NEW HORIZONS)", "from": 0, "to": 10, "unit": "microbars", "x": .06, "y": .6, "t0": r(a, 37.4), "t1": 1.4},
  {"type": "counter", "label": "MOINS QUE SUR TERRE", "from": 0, "to": 100000, "unit": "× env.", "x": .06, "y": .7, "t0": r(a, 40.9), "t1": 1.6},
  {"type": "label", "text": "presque rien à respirer", "size": 46, "x": .5, "y": .82, "tone": "yellow", "t0": r(a, 43.5), "dur": 2.6}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 5 distance 46.3-55.6
a, b = 46.3, 55.6
S.append(sh(a, b, [
  BG, SUN,
  {"type": "stamp", "text": "DANGER 3 · LA DISTANCE", "tone": "red", "x": .5, "y": .1, "rot": -.05, "size": 70, "t0": .05, "dur": 2.4},
  {"type": "counter", "label": "UN AN SUR PLUTON", "from": 0, "to": 248, "unit": "ans terrestres", "x": .06, "y": .24, "t0": r(a, 48.4), "t1": 2.2},
  {"type": "label", "text": "si tu y vas, tu ne reverras jamais", "size": 40, "x": .5, "y": .4, "t0": r(a, 51.9), "dur": 3.0},
  {"type": "label", "text": "la Terre telle qu'elle est", "size": 46, "x": .5, "y": .46, "tone": "yellow", "t0": r(a, 53.2), "dur": 2.4}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 6 Sputnik Planitia 55.6-73.8
a, b = 55.6, 73.8
S.append(sh(a, b, [
  BG, SUN,
  {"type": "stamp", "text": "PAS UN MONDE MORT", "tone": "green", "x": .5, "y": .07, "rot": -.05, "size": 64, "t0": .05, "dur": 2.6},
  {"type": "evidence", "src": "media/PIA19841.jpg", "credit": CR, "tag": "SPUTNIK PLANITIA · PLAINE D'AZOTE GELÉ · NEW HORIZONS", "x": .5, "y": .27, "w": 960, "h": 540, "t0": r(a, 58.5), "dur": 15.2, "zoom": .05},
  {"type": "label", "text": "son cœur de glace : Sputnik Planitia", "size": 38, "x": .5, "y": .5, "t0": r(a, 58.5), "dur": 3.0},
  {"type": "pill", "text": "SANS CRATÈRES D'IMPACT → SURFACE JEUNE", "size": 36, "x": .06, "y": .58, "t0": r(a, 61.7)},
  {"type": "counter", "label": "ÉPAISSEUR DE GLACE", "from": 0, "to": 4, "unit": "km minimum", "x": .06, "y": .66, "t0": r(a, 67.4), "t1": 1.0},
  {"type": "label", "text": "quelque chose la renouvelle", "size": 48, "x": .5, "y": .8, "tone": "yellow", "t0": r(a, 70.8), "dur": 2.8}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 7 verdict 73.8-82.8
a, b = 73.8, 82.8
S.append(sh(a, b, [
  BG, SUN,
  {"type": "big", "text": "VERDICT", "size": 120, "x": .5, "y": .12, "tone": "yellow", "t0": .1, "dur": 2.4},
  {"type": "stamp", "text": "LE FROID", "tone": "red", "x": .5, "y": .26, "rot": -.06, "size": 110, "t0": r(a, 77.5), "dur": 2.4},
  {"type": "label", "text": "ou le manque d'air", "size": 50, "x": .5, "y": .38, "t0": r(a, 78.4), "dur": 1.8},
  {"type": "label", "text": "tu ne tiendrais pas longtemps", "size": 46, "x": .5, "y": .46, "tone": "yellow", "t0": r(a, 80.0), "dur": 2.6}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 8 fin 82.8-92.11
a, b = 82.8, 92.11
S.append(sh(a, b, [
  {"type": "planet", **PLU, "x": 600, "y": 1500, "r": 640, "light": 2.6, "spin": .03}, SUN,
  {"type": "label", "text": "ce qu'il faut retenir", "size": 52, "x": .5, "y": .1, "tone": "yellow", "t0": r(a, 82.9), "dur": 1.5},
  {"type": "big", "text": "FROID, PAS MORT", "size": 96, "x": .5, "y": .22, "tone": "yellow", "t0": r(a, 84.5), "dur": 3.4},
  {"type": "big", "text": "ABONNE-TOI", "size": 150, "x": .5, "y": .4, "tone": "red", "t0": r(a, 90.0)}],
  {"zoomFrom": 1.1, "zoomTo": 1.0}, trans="fade"))
json.dump({"width": W, "height": H, "fps": 30, "k": 1, "shots": S}, open("scene.json", "w"), indent=1, ensure_ascii=False)
print(len(S), "shots, ends", S[-1]["end"])
for i in range(1, len(S)): assert abs(S[i]["start"] - S[i-1]["end"]) < .02, i
