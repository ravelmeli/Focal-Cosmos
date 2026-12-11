import json
W, H = 1080, 1920
def sh(a, b, els, cam=None, **kw):
    d = {"start": a, "end": b, "els": els}
    if cam: d["cam"] = cam
    d.update(kw); return d
def r(a, t): return round(t - a, 2)
S = []
BG = {"type": "sun", "x": 540, "y": 2250, "r": 800, "surface": True}
TOP = {"type": "sun", "x": 600, "y": 1650, "r": 560, "surface": True}
# 1 hook 0-6.1
a, b = 0, 6.1
S.append(sh(a, b, [
  TOP,
  {"type": "astronaut", "x": 300, "y": 1000, "s": 150, "vx": 8, "vy": 16, "rot": .3},
  {"type": "title", "text": "LE SOLEIL", "sub": "QU'EST-CE QUI TE TUE EN PREMIER ?", "tx": 80, "ty": 330, "t0": .3, "dur": 2.2},
  {"type": "label", "text": "tu te laisses tomber vers lui", "size": 44, "x": .5, "y": .17, "t0": 2.8, "dur": 3.0}],
  {"zoomFrom": 1, "zoomTo": 1.08}))
# 2 pas de sol 6.1-13.9
a, b = 6.1, 13.9
S.append(sh(a, b, [
  BG,
  {"type": "evidence", "src": "media/PIA26681.jpg", "credit": "NASA/SDO", "tag": "LE SOLEIL · SDO · 10 SEPT. 2025", "x": .5, "y": .27, "w": 600, "h": 600, "t0": r(a, 6.5), "dur": 7.2, "zoom": .05},
  {"type": "pill", "text": "PAS DE SOL : UNE BOULE DE GAZ", "size": 36, "x": .06, "y": .52, "t0": r(a, 7.4)},
  {"type": "counter", "label": "LA LUMIÈRE MET", "from": 0, "to": 8, "unit": "minutes env.", "x": .06, "y": .6, "t0": r(a, 9.4), "t1": 1.4},
  {"type": "label", "text": "toi, tu fonces dessus", "size": 46, "x": .5, "y": .74, "tone": "yellow", "t0": r(a, 11.8), "dur": 2.0}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 3 couronne 13.9-25.4
a, b = 13.9, 25.4
S.append(sh(a, b, [
  BG,
  {"type": "stamp", "text": "DANGER 1 · LA COURONNE", "tone": "red", "x": .5, "y": .07, "rot": -.05, "size": 70, "t0": .05, "dur": 3.0},
  {"type": "evidence", "src": "media/GSFC_20171208_Archive_e002054.jpg", "credit": "NASA/GSFC", "tag": "COURONNE SOLAIRE · ÉCLIPSE 2010 + IMAGES NASA", "x": .5, "y": .27, "w": 640, "h": 584, "t0": r(a, 16.0), "dur": 9.0, "zoom": .04},
  {"type": "counter", "label": "TEMPÉRATURE (ENV.)", "from": 0, "to": 1000000, "unit": "°C", "x": .06, "y": .52, "t0": r(a, 19.0), "t1": 1.6},
  {"type": "label", "text": "plus chaude que la surface elle-même", "size": 36, "x": .5, "y": .64, "tone": "yellow", "t0": r(a, 21.0), "dur": 2.4},
  {"type": "label", "text": "on cherche encore pourquoi", "size": 40, "x": .5, "y": .7, "t0": r(a, 23.2), "dur": 2.0}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 4 surface 25.4-32.3
a, b = 25.4, 32.3
S.append(sh(a, b, [
  BG,
  {"type": "stamp", "text": "DANGER 2 · LA SURFACE", "tone": "red", "x": .5, "y": .1, "rot": -.05, "size": 74, "t0": .05, "dur": 2.6},
  {"type": "counter", "label": "SURFACE (ENV.)", "from": 0, "to": 5500, "unit": "°C", "x": .06, "y": .26, "t0": r(a, 27.0), "t1": 1.6},
  {"type": "label", "text": "aucun matériau n'y survit", "size": 44, "x": .5, "y": .42, "tone": "yellow", "t0": r(a, 30.0), "dur": 2.2}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 5 invisible 32.3-42.0
a, b = 32.3, 42.0
S.append(sh(a, b, [
  BG,
  {"type": "stamp", "text": "DANGER 3 · L'INVISIBLE", "tone": "red", "x": .5, "y": .07, "rot": -.05, "size": 70, "t0": .05, "dur": 2.6},
  {"type": "evidence", "src": "media/PIA21958.jpg", "credit": "NASA/SDO", "tag": "ÉRUPTION SOLAIRE X8 · 10 SEPT. 2017", "x": .5, "y": .26, "w": 700, "h": 622, "t0": r(a, 33.2), "dur": 8.4, "zoom": .04},
  {"type": "pill", "text": "RAYONNEMENT · PARTICULES · ÉRUPTIONS", "size": 32, "x": .06, "y": .5, "t0": r(a, 35.0)},
  {"type": "label", "text": "bien plus que de la lumière", "size": 44, "x": .5, "y": .6, "tone": "yellow", "t0": r(a, 38.4), "dur": 3.0}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 6 coeur 42.0-46.7
a, b = 42.0, 46.7
S.append(sh(a, b, [
  BG,
  {"type": "label", "text": "au cœur du Soleil", "size": 48, "x": .5, "y": .1, "t0": .1, "dur": 2.0},
  {"type": "counter", "label": "CŒUR (PLUS DE)", "from": 0, "to": 15000000, "unit": "°C", "x": .06, "y": .22, "t0": r(a, 43.0), "t1": 1.6},
  {"type": "pill", "text": "LA FUSION FABRIQUE L'ÉNERGIE", "size": 34, "x": .06, "y": .34, "t0": r(a, 44.9)}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 7 Parker 46.7-60.0
a, b = 46.7, 60.0
S.append(sh(a, b, [
  BG,
  {"type": "pill", "text": "SEUL OBJET À S'EN APPROCHER", "size": 36, "x": .06, "y": .1, "t0": r(a, 47.0)},
  {"type": "big", "text": "PARKER SOLAR PROBE", "size": 76, "x": .5, "y": .2, "tone": "yellow", "t0": r(a, 48.5), "dur": 3.0},
  {"type": "counter", "label": "VITESSE (NASA)", "from": 0, "to": 692000, "unit": "km/h", "x": .06, "y": .32, "t0": r(a, 50.9), "t1": 1.8},
  {"type": "counter", "label": "BOUCLIER THERMIQUE (ENV.)", "from": 0, "to": 1400, "unit": "°C", "x": .06, "y": .46, "t0": r(a, 57.8), "t1": 1.2},
  {"type": "label", "text": "l'intérieur reste supportable", "size": 40, "x": .5, "y": .6, "t0": r(a, 54.2), "dur": 3.4}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 8 verdict 60.0-66.6
a, b = 60.0, 66.6
S.append(sh(a, b, [
  BG,
  {"type": "big", "text": "VERDICT", "size": 120, "x": .5, "y": .12, "tone": "yellow", "t0": .1, "dur": 2.0},
  {"type": "stamp", "text": "LA COURONNE", "tone": "red", "x": .5, "y": .26, "rot": -.06, "size": 100, "t0": r(a, 62.0), "dur": 2.6},
  {"type": "label", "text": "bien avant la surface", "size": 48, "x": .5, "y": .38, "tone": "yellow", "t0": r(a, 63.4), "dur": 2.6}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 9 a verifier 66.6-73.2
a, b = 66.6, 73.2
S.append(sh(a, b, [
  BG,
  {"type": "stamp", "text": "À VÉRIFIER", "tone": "yellow", "x": .5, "y": .1, "rot": -.05, "size": 90, "t0": .1, "dur": 2.6},
  {"type": "pill", "text": "1 MILLION DE °C = GAZ TRÈS PEU DENSES", "size": 32, "x": .06, "y": .24, "t0": r(a, 68.4)},
  {"type": "label", "text": "ce n'est pas comme plonger dans un four", "size": 36, "x": .5, "y": .36, "tone": "yellow", "t0": r(a, 71.4), "dur": 1.8}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 10 fin 73.2-81.56
a, b = 73.2, 81.56
S.append(sh(a, b, [
  TOP,
  {"type": "label", "text": "ce qu'il faut retenir", "size": 52, "x": .5, "y": .1, "tone": "yellow", "t0": r(a, 73.3), "dur": 1.8},
  {"type": "big", "text": "PLUS CHAUD EN HAUT", "size": 84, "x": .5, "y": .2, "tone": "yellow", "t0": r(a, 74.4), "dur": 2.4},
  {"type": "big", "text": "QU'EN BAS", "size": 96, "x": .5, "y": .28, "tone": "yellow", "t0": r(a, 75.2), "dur": 1.8},
  {"type": "big", "text": "ABONNE-TOI", "size": 150, "x": .5, "y": .44, "tone": "red", "t0": r(a, 79.6)}],
  {"zoomFrom": 1.1, "zoomTo": 1.0}, trans="fade"))
json.dump({"width": W, "height": H, "fps": 30, "k": 1, "shots": S}, open("scene.json", "w"), indent=1, ensure_ascii=False)
print(len(S), "shots, ends", S[-1]["end"])
for i in range(1, len(S)): assert abs(S[i]["start"] - S[i-1]["end"]) < .02, i
