import json
W, H = 1080, 1920
def sh(a, b, els, cam=None, **kw):
    d = {"start": a, "end": b, "els": els}
    if cam: d["cam"] = cam
    d.update(kw); return d
def r(a, t): return round(t - a, 2)
S = []
CR = "NASA/JPL · Cassini"
TI = {"kind": "titan", "seed": 8}
BG = {"type": "planet", **TI, "x": 540, "y": 2150, "r": 900, "light": -1.6, "spin": .02}
SUN = {"type": "sun", "x": 90, "y": 1780, "r": 18}
# 1 hook 0-10.6
a, b = 0, 10.6
S.append(sh(a, b, [
  {"type": "planet", **TI, "x": 600, "y": 1500, "r": 640, "light": 2.6, "spin": .03}, SUN,
  {"type": "astronaut", "x": 300, "y": 950, "s": 150, "vx": 8, "vy": 16, "rot": .3},
  {"type": "title", "text": "TITAN", "sub": "QU'EST-CE QUI TE TUE EN PREMIER ?", "tx": 80, "ty": 330, "t0": .3, "dur": 2.2},
  {"type": "label", "text": "nuages, pluie, rivières, lacs", "size": 44, "x": .5, "y": .17, "t0": 2.0, "dur": 3.0},
  {"type": "label", "text": "faux : il ne pleut pas de l'eau", "size": 42, "x": .5, "y": .24, "tone": "yellow", "t0": 5.6, "dur": 3.4}],
  {"zoomFrom": 1, "zoomTo": 1.08}))
# 2 froid 10.6-19.6
a, b = 10.6, 19.6
S.append(sh(a, b, [
  BG, SUN,
  {"type": "stamp", "text": "DANGER 1 · LE FROID", "tone": "red", "x": .5, "y": .1, "rot": -.05, "size": 78, "t0": .3, "dur": 2.6},
  {"type": "counter", "label": "SURFACE (ENV.)", "from": 0, "to": -179, "unit": "°C", "x": .06, "y": .26, "t0": r(a, 13.4), "t1": 1.6},
  {"type": "label", "text": "jour et nuit", "size": 46, "x": .5, "y": .4, "t0": r(a, 16.0), "dur": 1.6},
  {"type": "label", "text": "ton thermomètre ne s'en remettra pas", "size": 36, "x": .5, "y": .47, "tone": "yellow", "t0": r(a, 17.4), "dur": 2.0}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 3 air 19.6-30.1
a, b = 19.6, 30.1
S.append(sh(a, b, [
  BG, SUN,
  {"type": "stamp", "text": "DANGER 2 · L'AIR", "tone": "red", "x": .5, "y": .07, "rot": -.05, "size": 78, "t0": .3, "dur": 2.6},
  {"type": "evidence", "src": "media/PIA14602.jpg", "credit": CR, "tag": "TITAN · COULEURS NATURELLES · CASSINI", "x": .5, "y": .25, "w": 480, "h": 480, "t0": r(a, 20.4), "dur": 9.4, "zoom": .05},
  {"type": "counter", "label": "AZOTE (ENV.)", "from": 0, "to": 95, "unit": "%", "x": .06, "y": .5, "t0": r(a, 22.8), "t1": 1.2},
  {"type": "counter", "label": "MÉTHANE (ENV.)", "from": 0, "to": 5, "unit": "%", "x": .06, "y": .6, "t0": r(a, 25.4), "t1": 1.0},
  {"type": "label", "text": "respire un grand coup... enfin, essaie", "size": 36, "x": .5, "y": .74, "tone": "yellow", "t0": r(a, 27.4), "dur": 2.6}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 4 lacs 30.1-41.3
a, b = 30.1, 41.3
S.append(sh(a, b, [
  BG, SUN,
  {"type": "stamp", "text": "DANGER 3 · LES LACS", "tone": "red", "x": .5, "y": .07, "rot": -.05, "size": 78, "t0": .3, "dur": 2.6},
  {"type": "evidence", "src": "media/PIA21434.jpg", "credit": CR, "tag": "MERS DE KRAKEN ET LIGEIA · CASSINI · 2017", "x": .5, "y": .26, "w": 900, "h": 592, "t0": r(a, 31.0), "dur": 10.0, "zoom": .04},
  {"type": "pill", "text": "MÉTHANE ET ÉTHANE LIQUIDES", "size": 36, "x": .06, "y": .5, "t0": r(a, 32.4)},
  {"type": "label", "text": "certains aussi grands que les Grands Lacs", "size": 34, "x": .5, "y": .62, "t0": r(a, 35.0), "dur": 3.0},
  {"type": "label", "text": "tu veux te baigner ? à -179 °C ?", "size": 32, "x": .5, "y": .7, "tone": "yellow", "t0": r(a, 38.0), "dur": 3.2}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 5 pression 41.3-47.6
a, b = 41.3, 47.6
S.append(sh(a, b, [
  BG, SUN,
  {"type": "label", "text": "une bonne nouvelle, quand même", "size": 44, "x": .5, "y": .1, "tone": "green", "t0": r(a, 41.6), "dur": 2.6},
  {"type": "counter", "label": "PRESSION AU SOL (ENV.)", "from": 0, "to": 1.5, "unit": "× la Terre", "decimals": 1, "x": .06, "y": .22, "t0": r(a, 43.0), "t1": 1.4},
  {"type": "label", "text": "au moins, rien ne t'écrase", "size": 46, "x": .5, "y": .38, "tone": "yellow", "t0": r(a, 45.4), "dur": 2.0}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 6 Huygens 47.6-64.8
a, b = 47.6, 64.8
S.append(sh(a, b, [
  BG, SUN,
  {"type": "label", "text": "on y a déjà posé une sonde", "size": 42, "x": .5, "y": .06, "t0": r(a, 47.8), "dur": 2.2},
  {"type": "evidence", "src": "media/PIA06173.jpg", "credit": "NASA/JPL · ESA · Huygens", "tag": "HUYGENS · CARTE DE LA DESCENTE · 2005", "x": .5, "y": .24, "w": 800, "h": 640, "t0": r(a, 48.4), "dur": 16.0, "zoom": .04},
  {"type": "big", "text": "14 JANV. 2005", "size": 88, "x": .5, "y": .46, "tone": "yellow", "t0": r(a, 49.7), "dur": 3.2},
  {"type": "counter", "label": "DESCENTE SOUS PARACHUTE (ENV.)", "from": 0, "to": 2.5, "unit": "heures", "decimals": 1, "x": .06, "y": .56, "t0": r(a, 53.4), "t1": 1.2},
  {"type": "pill", "text": "1er ATTERRISSAGE DU SYSTÈME SOLAIRE EXTÉRIEUR", "size": 30, "x": .06, "y": .68, "t0": r(a, 56.2)},
  {"type": "label", "text": "neige tassée ou sable mouillé", "size": 40, "x": .5, "y": .78, "tone": "yellow", "t0": r(a, 59.6), "dur": 2.8},
  {"type": "label", "text": "des cailloux de glace d'eau sale", "size": 38, "x": .5, "y": .84, "t0": r(a, 62.4), "dur": 2.2}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 7 options + verdict 64.8-74.6
a, b = 64.8, 74.6
S.append(sh(a, b, [
  BG, SUN,
  {"type": "label", "text": "alors, tes options", "size": 46, "x": .5, "y": .1, "t0": r(a, 65.2), "dur": 1.6},
  {"type": "pill", "text": "RESPIRER L'AIR : AZOTE ET MÉTHANE", "size": 34, "x": .06, "y": .2, "t0": r(a, 66.6)},
  {"type": "pill", "text": "TE BAIGNER : MÉTHANE LIQUIDE À -179 °C", "size": 32, "x": .06, "y": .28, "t0": r(a, 68.4)},
  {"type": "big", "text": "VERDICT", "size": 110, "x": .5, "y": .42, "tone": "yellow", "t0": r(a, 72.2), "dur": 2.4},
  {"type": "stamp", "text": "LE FROID", "tone": "red", "x": .5, "y": .54, "rot": -.06, "size": 110, "t0": r(a, 73.3), "dur": 1.3}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 8 Dragonfly 74.6-81.5
a, b = 74.6, 81.5
S.append(sh(a, b, [
  BG, SUN,
  {"type": "label", "text": "mais on y retourne", "size": 48, "x": .5, "y": .1, "t0": r(a, 74.8), "dur": 2.2},
  {"type": "pill", "text": "DRAGONFLY · NASA · DRONE À ROTORS", "size": 34, "x": .06, "y": .22, "t0": r(a, 77.6)},
  {"type": "big", "text": "ARRIVÉE : 2034", "size": 100, "x": .5, "y": .36, "tone": "yellow", "t0": r(a, 79.8), "dur": 1.7}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 9 fin 81.5-89.09
a, b = 81.5, 89.09
S.append(sh(a, b, [
  {"type": "planet", **TI, "x": 600, "y": 1500, "r": 640, "light": 2.6, "spin": .03}, SUN,
  {"type": "label", "text": "ce qu'il faut retenir", "size": 52, "x": .5, "y": .1, "tone": "yellow", "t0": r(a, 81.6), "dur": 1.8},
  {"type": "big", "text": "COMME LA TERRE", "size": 90, "x": .5, "y": .2, "tone": "yellow", "t0": r(a, 82.5), "dur": 2.8},
  {"type": "big", "text": "MAIS PAS COMME CHEZ NOUS", "size": 62, "x": .5, "y": .28, "tone": "yellow", "t0": r(a, 83.6), "dur": 2.6},
  {"type": "big", "text": "ABONNE-TOI", "size": 150, "x": .5, "y": .44, "tone": "red", "t0": r(a, 86.0)}],
  {"zoomFrom": 1.1, "zoomTo": 1.0}, trans="fade"))
json.dump({"width": W, "height": H, "fps": 30, "k": 1, "shots": S}, open("scene.json", "w"), indent=1, ensure_ascii=False)
print(len(S), "shots, ends", S[-1]["end"])
for i in range(1, len(S)): assert abs(S[i]["start"] - S[i-1]["end"]) < .02, i
