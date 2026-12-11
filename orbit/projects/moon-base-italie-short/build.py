import json
W, H = 1080, 1920
def sh(a, b, els, cam=None, **kw):
    d = {"start": a, "end": b, "els": els}
    if cam: d["cam"] = cam
    d.update(kw); return d
def r(a, t): return round(t - a, 2)
S = []
CR = "NASA/Aubrey Gemignani"
MOON = {"kind": "moon", "seed": 9}
BG = {"type": "planet", **MOON, "x": 540, "y": 2150, "r": 900, "light": -1.6, "spin": .02}
SUN = {"type": "sun", "x": 90, "y": 1780, "r": 18}
# 1 hook 0-4.9
a, b = 0, 4.9
S.append(sh(a, b, [
  {"type": "planet", **MOON, "x": 600, "y": 1500, "r": 640, "light": 2.6, "spin": .03}, SUN,
  {"type": "astronaut", "x": 300, "y": 950, "s": 150, "vx": 8, "vy": 16, "rot": .3},
  {"type": "title", "text": "MOON BASE", "sub": "LE PREMIER HABITAT SERA ITALIEN", "tx": 80, "ty": 330, "t0": .3, "dur": 2.2},
  {"type": "label", "text": "sur la Lune", "size": 46, "x": .5, "y": .17, "t0": 2.8, "dur": 2.0}],
  {"zoomFrom": 1, "zoomTo": 1.08}))
# 2 signature 4.9-17.9
a, b = 4.9, 17.9
S.append(sh(a, b, [
  BG, SUN,
  {"type": "evidence", "src": "media/NHQ202612080001.jpg", "credit": CR, "tag": "SIGNATURE · 8 DÉC. 2026 · AMBASSADE D'ITALIE", "x": .5, "y": .24, "w": 940, "h": 587, "t0": r(a, 5.4), "dur": 12.2, "zoom": .05},
  {"type": "big", "text": "8 DÉC. 2026", "size": 96, "x": .5, "y": .46, "tone": "yellow", "t0": r(a, 5.6), "dur": 3.4},
  {"type": "pill", "text": "JARED ISAACMAN · NASA", "size": 36, "x": .06, "y": .56, "t0": r(a, 8.6)},
  {"type": "pill", "text": "MARIO COSPITO · ASI", "size": 36, "x": .06, "y": .64, "t0": r(a, 12.0)},
  {"type": "label", "text": "à l'ambassade d'Italie, Washington", "size": 38, "x": .5, "y": .76, "tone": "yellow", "t0": r(a, 14.8), "dur": 2.8}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 3 moon base 17.9-31.6
a, b = 17.9, 31.6
S.append(sh(a, b, [
  BG, SUN,
  {"type": "label", "text": "Moon Base : la base lunaire de la NASA", "size": 38, "x": .5, "y": .1, "t0": r(a, 18.3), "dur": 3.6},
  {"type": "pill", "text": "PRÈS DU PÔLE SUD DE LA LUNE", "size": 38, "x": .06, "y": .22, "t0": r(a, 22.2)},
  {"type": "big", "text": "MPH", "size": 160, "x": .5, "y": .38, "tone": "yellow", "t0": r(a, 29.0), "dur": 2.4},
  {"type": "label", "text": "Multi-Purpose Habitation", "size": 44, "x": .5, "y": .3, "t0": r(a, 27.2), "dur": 4.0},
  {"type": "label", "text": "sa première pièce maîtresse", "size": 40, "x": .5, "y": .48, "tone": "yellow", "t0": r(a, 24.6), "dur": 2.4}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 4 partage 31.6-40.4
a, b = 31.6, 40.4
S.append(sh(a, b, [
  BG, SUN,
  {"type": "stamp", "text": "LE PARTAGE", "tone": "green", "x": .5, "y": .08, "rot": -.05, "size": 80, "t0": .05, "dur": 2.4},
  {"type": "evidence", "src": "media/NHQ202612080003.jpg", "credit": CR, "tag": "POIGNÉE DE MAIN · 8 DÉC. 2026", "x": .5, "y": .27, "w": 840, "h": 547, "t0": r(a, 32.0), "dur": 8.2, "zoom": .04},
  {"type": "pill", "text": "ITALIE : CONÇOIT ET FABRIQUE", "size": 34, "x": .06, "y": .52, "t0": r(a, 33.7)},
  {"type": "pill", "text": "NASA : INTÈGRE, LANCE, DÉPOSE", "size": 34, "x": .06, "y": .6, "t0": r(a, 36.2)}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 5 30 jours 40.4-54.3
a, b = 40.4, 54.3
S.append(sh(a, b, [
  BG, SUN,
  {"type": "counter", "label": "SÉJOUR POSSIBLE (UNIVERSE TODAY)", "from": 0, "to": 30, "unit": "jours", "x": .06, "y": .14, "t0": r(a, 43.6), "t1": 1.4},
  {"type": "pill", "text": "SORTIES PLUS LONGUES ET PLUS LOINTAINES", "size": 32, "x": .06, "y": .28, "t0": r(a, 45.6)},
  {"type": "counter", "label": "EN ÉCHANGE POUR L'ITALIE", "from": 0, "to": 2, "unit": "vols d'astronautes", "x": .06, "y": .4, "t0": r(a, 49.8), "t1": 1.0},
  {"type": "label", "text": "sans date fixée", "size": 48, "x": .5, "y": .55, "tone": "yellow", "t0": r(a, 52.4), "dur": 1.8}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 6 2023 54.3-63.8
a, b = 54.3, 63.8
S.append(sh(a, b, [
  BG, SUN,
  {"type": "label", "text": "pas une idée de dernière minute", "size": 42, "x": .5, "y": .1, "t0": r(a, 54.8), "dur": 2.6},
  {"type": "big", "text": "DÈS 2023", "size": 130, "x": .5, "y": .22, "tone": "yellow", "t0": r(a, 56.8), "dur": 3.6},
  {"type": "pill", "text": "ASI + THALES ALENIA SPACE ITALIA", "size": 34, "x": .06, "y": .36, "t0": r(a, 58.4)},
  {"type": "label", "text": "premiers travaux sur ce module", "size": 42, "x": .5, "y": .48, "t0": r(a, 61.0), "dur": 2.6}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 7 a verifier 63.8-72.9
a, b = 63.8, 72.9
S.append(sh(a, b, [
  BG, SUN,
  {"type": "stamp", "text": "À VÉRIFIER", "tone": "yellow", "x": .5, "y": .1, "rot": -.05, "size": 90, "t0": .1, "dur": 2.6},
  {"type": "pill", "text": "AUCUN CALENDRIER ANNONCÉ", "size": 36, "x": .06, "y": .24, "t0": r(a, 65.6)},
  {"type": "pill", "text": "PAS DE DATE DE LANCEMENT", "size": 36, "x": .06, "y": .32, "t0": r(a, 67.4)},
  {"type": "pill", "text": "PAS D'ÉQUIPAGE DÉSIGNÉ", "size": 36, "x": .06, "y": .4, "t0": r(a, 68.8)},
  {"type": "pill", "text": "PLANNINGS À DÉFINIR", "size": 36, "x": .06, "y": .48, "t0": r(a, 70.2)}],
  {"zoomFrom": 1.0, "zoomTo": 1.05}))
# 8 fin 72.9-82.79
a, b = 72.9, 82.79
S.append(sh(a, b, [
  {"type": "planet", **MOON, "x": 600, "y": 1500, "r": 640, "light": 2.6, "spin": .03}, SUN,
  {"type": "label", "text": "ce qu'il faut retenir", "size": 52, "x": .5, "y": .1, "tone": "yellow", "t0": r(a, 73.0), "dur": 1.8},
  {"type": "label", "text": "sur la Lune, la première maison", "size": 42, "x": .5, "y": .2, "t0": r(a, 73.8), "dur": 3.0},
  {"type": "big", "text": "SERA ITALIENNE", "size": 96, "x": .5, "y": .3, "tone": "yellow", "t0": r(a, 76.8), "dur": 2.8},
  {"type": "label", "text": "(la NASA la lance)", "size": 40, "x": .5, "y": .38, "t0": r(a, 77.8), "dur": 2.2},
  {"type": "big", "text": "ABONNE-TOI", "size": 150, "x": .5, "y": .5, "tone": "red", "t0": r(a, 80.6)}],
  {"zoomFrom": 1.1, "zoomTo": 1.0}, trans="fade"))
json.dump({"width": W, "height": H, "fps": 30, "k": 1, "shots": S}, open("scene.json", "w"), indent=1, ensure_ascii=False)
print(len(S), "shots, ends", S[-1]["end"])
for i in range(1, len(S)): assert abs(S[i]["start"] - S[i-1]["end"]) < .02, i
