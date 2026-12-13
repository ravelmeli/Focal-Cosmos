import json
W, H = 1920, 1080
S = []
class Shot:
    def __init__(self, a, b, cam=None, **kw):
        self.a, self.b = a, b; self.els = []; self.cam = cam or {"zoomFrom": 1.0, "zoomTo": 1.05}; self.kw = kw
    def add(self, t, **e):
        e["t0"] = round(0 if t is None else t - self.a, 2); self.els.append(e); return self
    def world(self, **e): self.els.append(e); return self
    def done(self, last=None):
        d = {"start": round(self.a, 2), "end": round(self.b if last is None else last, 2), "els": self.els, "cam": self.cam}
        d.update(self.kw); S.append(d)
def sh(a, b, tag=None, date=None, **kw):
    s = Shot(a, b, **kw)
    if date: s.add(None, type="big", text=date, size=100, x=.85, y=.12, tone="yellow", dur=round(b - a, 2))
    if tag: s.add(None, type="tag", text=tag, x=.03, y=.05)
    return s
PL = lambda kind, x, y, r, **k: {"type": "planet", "kind": kind, "seed": k.get("seed", 3), "x": x, "y": y, "r": r, "light": k.get("light", -1.6), "spin": k.get("spin", .01)}
def ev(s, t, src, credit, tag, x, y, w, h, dur, zoom=.05):
    s.add(t, type="evidence", src="media/" + src, credit=credit, tag=tag, x=x, y=y, w=w, h=h, dur=dur, zoom=zoom)
def ctr(s, t, label, to, unit, y, frm=0, dec=0, t1=1.2, x=.04):
    s.add(t, type="counter", label=label, **{"from": frm, "to": to, "unit": unit, "x": x, "y": y, "t1": t1, "decimals": dec})
def pill(s, t, text, y, tone=None, x=.04, size=38):
    kw = {"tone": "red"} if tone else {}
    s.add(t, type="pill", text=text, size=size, x=x, y=y, **kw)
def lab(s, t, text, y, x=.4, size=48, tone=None, dur=3):
    kw = {"tone": tone} if tone else {}
    s.add(t, type="label", text=text, size=size, x=x, y=y, dur=dur, **kw)
def stp(s, t, text, x, y, size=70, tone=None, rot=-.06, dur=3):
    kw = {"tone": tone} if tone else {}
    s.add(t, type="stamp", text=text, x=x, y=y, size=size, rot=rot, dur=dur, **kw)
EARTH = lambda x, y, r: PL("earth", x, y, r, seed=2, light=2.6, spin=.03)
SUN = lambda x, y, r: {"type": "sun", "x": x, "y": y, "r": r, "surface": True}
JUP = lambda x, y, r: PL("jupiter", x, y, r, seed=3, light=-1.6)
BGE = lambda: EARTH(1650, 1050, 330)
CR = "NASA/JPL"
# 1 hook 0-20.6
s = sh(0, 20.6, cam={"zoomFrom": 1, "zoomTo": 1.1, "fx": .65}); s.world(**EARTH(1450, 600, 300)); s.world(type="astronaut", x=700, y=700, s=70, vx=12, rot=.3)
s.add(.3, type="title", text="PLATO", sub="LA CHASSE À LA SECONDE TERRE", dur=4.4)
ctr(s, 1.6, "PLANÈTES CONFIRMÉES", 6000, "+", .45, t1=3.0)
stp(s, 8.7, "PAS VRAIMENT", .3, .75, 70, "red", -.05, 3.0)
s.add(15.9, type="big", text="26 YEUX", size=110, x=.4, y=.3, tone="yellow", dur=4.4); s.done()
# 2 promesse 20.6-40.6
s = sh(20.6, 40.6); s.world(**EARTH(1550, 600, 280))
lab(s, 20.8, "AU PROGRAMME", .1, .4, 50, "yellow", 4)
s.add(23.0, type="options", title="DANS CETTE VIDÉO", sc=1.4, x=.04, y=.25, items=[{"text": "POURQUOI UNE JUMELLE DE LA TERRE EST SI DURE À TROUVER", "at": 0.8}, {"text": "COMMENT PLATO S'Y PREND", "at": 6.0}, {"text": "OÙ EN EST LA MISSION", "at": 10.0}, {"text": "CE QU'IL NE POURRA PAS FAIRE", "at": 14.0}], dur=17.0); s.done()
# 3 regle 40.6-48.3
s = sh(40.6, 48.3); s.world(**EARTH(1550, 600, 280))
lab(s, 40.8, "UNE RÈGLE À RETENIR", .12, .4, 58, "yellow", 5)
s.add(43.4, type="big", text="TROUVER UNE PLANÈTE", size=76, x=.4, y=.4, dur=4.5); s.add(45.4, type="big", text="≠ TROUVER UNE TERRE", size=76, x=.4, y=.58, tone="yellow", dur=2.7); s.done()
# 4 1995 48.3-80.3
s = sh(48.3, 80.3, date="1995", tag="51 PÉGASE b"); s.world(**SUN(1550, 560, 230)); s.world(**JUP(1130, 560, 38))
lab(s, 48.5, "COMMENÇONS PAR LE DÉBUT", .12, .4, 46, "yellow", 3)
stp(s, 49.9, "6 OCT. 1995", .3, .75, 66, "red", -.05, 3.5)
pill(s, 52.0, "MICHEL MAYOR · DIDIER QUELOZ", .24, size=40); pill(s, 59.2, "51 PÉGASE b", .34, "r", size=44)
ctr(s, 62.4, "UN TOUR DE SON ÉTOILE", 4, "jours", .46, t1=1.4); pill(s, 71.0, "AVANT : PLANÈTES AUTOUR DE PULSARS", .6, size=36); pill(s, 74.3, "1RE AUTOUR D'UNE ÉTOILE COMME LE SOLEIL", .7, size=36)
stp(s, 77.2, "NOBEL DE PHYSIQUE 2019", .3, .88, 54, "green", -.04, 3.0); s.done()
# 5 liste 80.3-126.4
s = sh(80.3, 98.9, date="6 445", tag="EXOPLANÈTES"); s.world(**EARTH(1700, 1000, 300))
lab(s, 80.5, "LA LISTE S'ALLONGE", .1, .4, 48, "yellow", 2.4)
pill(s, 83.2, "SEPT. 2025 · LE CAP DES 6 000", .22, size=40); ctr(s, 88.0, "ARCHIVE NASA · OCT. 2026", 6445, "planètes", .36, t1=2.0); lab(s, 93.4, "ELLE GROSSIT CHAQUE SEMAINE", .6, .4, 40, dur=2.4); s.done()
s = sh(98.9, 111.2, tag="EXOPLANÈTES"); s.world(**EARTH(1700, 1000, 300))
lab(s, 99.0, "FACILES À REPÉRER : ELLES SONT EXTRÊMES", .12, .4, 40, "yellow", 4.5); pill(s, 103.6, "GÉANTES ÉNORMES", .3, size=40); pill(s, 106.0, "MONDES BRÛLANTS COLLÉS À LEUR ÉTOILE", .42, "r", size=40)
lab(s, 108.9, "CE QUE LES ASTRONOMES CHERCHENT, C'EST AUTRE CHOSE", .7, .4, 34, "yellow", 2.3); s.done()
s = sh(111.2, 126.4, tag="ZONE HABITABLE"); s.world(**EARTH(1700, 1000, 300))
ev(s, 111.4, "PIA19827.jpg", CR, "PETITES PLANÈTES DE LA ZONE HABITABLE · KEPLER", .68, .5, 780, 585, 14.5, .04)
pill(s, 111.6, "TAILLE DE LA TERRE", .22, size=38); pill(s, 113.8, "ÉTOILE COMME LE SOLEIL", .32, size=38); pill(s, 116.4, "EAU LIQUIDE POSSIBLE", .42, size=38)
stp(s, 119.9, "ZONE HABITABLE", .2, .62, 60, "yellow", -.04, 3.0); stp(s, 123.1, "LE CAS LE PLUS DIFFICILE", .2, .78, 48, "red", -.05, 3.2); s.done()
# 6 transit 126.4-172.1
s = sh(126.4, 145.2, tag="LE TRANSIT"); s.world(**SUN(1450, 560, 270)); s.world(**EARTH(1450, 560, 13))
lab(s, 126.6, "COMMENT REPÈRE-T-ON UNE PLANÈTE ?", .1, .4, 44, "yellow", 2.4)
s.add(129.6, type="big", text="LE TRANSIT", size=100, x=.4, y=.25, tone="yellow", dur=3.0)
pill(s, 131.9, "UNE PLANÈTE PASSE DEVANT SON ÉTOILE", .4, size=38); pill(s, 137.7, "LA LUMIÈRE BAISSE… PUIS REMONTE", .5, size=38); pill(s, 141.4, "RÉGULIER = UNE PLANÈTE EN ORBITE", .6, "r", size=38); s.done()
s = sh(145.2, 172.1, tag="LE TRANSIT"); s.world(**SUN(1450, 560, 270)); s.world(**EARTH(1450, 560, 13))
lab(s, 145.3, "LA TERRE VUE DE LOIN", .1, .4, 40, dur=3.6); ctr(s, 149.0, "LUMIÈRE CACHÉE (ENV.)", .008, "%", .25, dec=3, t1=1.6); lab(s, 154.0, "ORDRE DE GRANDEUR, NON VÉRIFIÉ", .45, .4, 32, "yellow", 4.0)
stp(s, 158.8, "1 FOIS PAR AN", .3, .62, 64, "red", -.05, 3.0); lab(s, 162.5, "IL FAUT EN VOIR PLUSIEURS", .75, .4, 42, dur=2.2)
s.add(165.0, type="big", text="DES ANNÉES D'OBSERVATION", size=64, x=.4, y=.88, tone="yellow", dur=6.5); s.done()
# 7 Kepler 172.1-198.9
s = sh(172.1, 198.9, date="KEPLER", tag="KEPLER · NASA"); s.world(**EARTH(1700, 1000, 280))
ev(s, 172.5, "PIA11825.jpg", "NASA/JPL · illustration", "ILLUSTRATION · LE TÉLESCOPE KEPLER", .72, .5, 330, 586, 25.5, .04)
stp(s, 175.6, "LANCÉ LE 6 MARS 2009", .3, .22, 54, "yellow", -.04, 4.0)
ctr(s, 178.0, "ÉTOILES OBSERVÉES (WIKIPÉDIA)", 500000, "+", .38, t1=2.0); ctr(s, 181.4, "PLANÈTES (NASA)", 2600, "+", .52, t1=2.0); lab(s, 185.8, "C'EST ÉNORME", .66, .4, 46, "green", 1.0)
lab(s, 187.5, "MAIS : PETITE ZONE DU CIEL, ÉTOILES FAIBLES", .8, .4, 34, dur=4.5); lab(s, 192.6, "MASSE, ATMOSPHÈRE : PRESQUE IMPOSSIBLE", .9, .4, 34, "yellow", 5.5); s.done()
# 8 TESS 198.9-227.4
s = sh(198.9, 227.4, date="TESS", tag="TESS · NASA"); s.world(**EARTH(1700, 1000, 280))
ev(s, 199.0, "KSC0135.jpg", "NASA/KSC/Ben Smegelsky", "TESS ARRIVE À KENNEDY · 2018", .66, .5, 780, 520, 26, .03)
stp(s, 198.9 + .3, "18 AVRIL 2018", .3, .2, 54, "yellow", -.04, 3.6)
pill(s, 203.5, "MÊME TECHNIQUE", .35, size=38); pill(s, 205.0, "ÉTOILES BRILLANTES ET PROCHES", .45, size=36); stp(s, 208.4, "MAIS PAS ASSEZ LONGTEMPS", .3, .62, 46, "red", -.04, 4.0)
lab(s, 214.8, "PLUS EFFICACE POUR LES PLANÈTES RAPIDES", .78, .4, 34, dur=3.0)
lab(s, 217.6, "IL MANQUAIT UN TÉLESCOPE QUI FASSE LES DEUX", .88, .4, 36, "yellow", 4.0)
pill(s, 220.3, "ÉTOILES BRILLANTES", .7, size=38); pill(s, 223.0, "TRÈS LONGTEMPS", .8, "r", size=38); s.done()
# 9 nom 227.4-242.0
s = sh(227.4, 242.0, date="PLATO", tag="PLATO · ESA"); s.world(**SUN(1500, 560, 240))
stp(s, 227.5, "ESA · SÉLECTIONNÉE EN 2014", .3, .2, 52, "yellow", -.04, 3.4)
s.add(231.4, type="big", text="PLANETARY TRANSITS", size=64, x=.4, y=.42, dur=3.0); s.add(233.8, type="big", text="AND OSCILLATIONS OF STARS", size=64, x=.4, y=.52, dur=3.8)
pill(s, 235.0, "TRANSITS DE PLANÈTES", .66, size=38); pill(s, 236.6, "OSCILLATIONS D'ÉTOILES", .76, "r", size=38); lab(s, 238.2, "C'EST LÀ QU'ELLE DEVIENT ORIGINALE", .9, .4, 36, "yellow", 3.4); s.done()
# 10 cameras 242.0-269.8
s = sh(242.0, 269.8, date="LA MACHINE", tag="PLATO · CAMÉRAS"); s.world(**EARTH(1700, 1000, 280))
lab(s, 242.1, "VOYONS LA MACHINE", .1, .4, 46, "yellow", 1.6)
ctr(s, 243.1, "CAMÉRAS", 26, "", .2, t1=1.2); ctr(s, 245.8, "NORMALES · LECTURE TOUTES LES 25 s", 24, "", .35, t1=1.2); ctr(s, 248.6, "RAPIDES · LECTURE TOUTES LES 2,5 s", 2, "", .5, t1=1.0)
pill(s, 252.0, "4 GROUPES DE 6", .66, size=38); ctr(s, 254.6, "PUPILLE PAR CAMÉRA", 120, "mm", .78, t1=1.0); ctr(s, 256.6, "CHAMP PAR CAMÉRA", 1100, "deg²", .2, t1=1.2, x=.5)
ctr(s, 259.7, "CHAMP TOTAL", 2250, "deg²", .38, t1=1.6, x=.5); lab(s, 264.6, "DES MILLIERS DE FOIS LA PLEINE LUNE", .62, .72, 36, "yellow", 4.5); s.done()
# 11 sonde 269.8-284.0
s = sh(269.8, 284.0, tag="PLATO · SONDE"); s.world(**EARTH(1700, 1000, 280))
ctr(s, 269.9, "MASSE AU LANCEMENT (ENV.)", 2500, "kg", .2, t1=1.4); ctr(s, 272.9, "REPLIÉE (ENV.)", 3.5, "m", .36, dec=1, t1=1.2); ctr(s, 276.4, "DÉPLOYÉE (ENV.)", 9, "m", .52, t1=1.2); ctr(s, 278.8, "PUISSANCE (ENV.)", 3000, "W", .68, t1=1.2)
pill(s, 281.5, "MAÎTRE D'ŒUVRE : OHB (ALLEMAGNE)", .86, size=38); s.done()
# 12 L2 284.0-303.9
s = sh(284.0, 303.9, tag="POINT L2"); s.world(**SUN(260, 560, 110)); s.world(**EARTH(1000, 560, 70)); s.world(**EARTH(1250, 560, 8))
lab(s, 284.2, "OÙ VA-T-ELLE ?", .1, .4, 48, "yellow", 1.4); stp(s, 285.5, "POINT DE LAGRANGE L2", .3, .25, 56, "yellow", -.04, 4.2)
lab(s, 286.0, "DERRIÈRE LA TERRE, CÔTÉ OPPOSÉ AU SOLEIL", .85, .4, 36, dur=3.6); pill(s, 289.9, "COMME LE TÉLESCOPE JAMES WEBB", .38, x=.3, size=38); lab(s, 286.0, "L2", .6, .65, 40, "yellow", 17.0)
lab(s, 292.7, "POURQUOI LÀ ?", .5, .4, 44, "yellow", 1.4); lab(s, 293.9, "STABLE, CALME, REGARD CONTINU", .6, .4, 38, dur=5.5); ctr(s, 301.4, "TRAJET (ENV.)", 30, "jours", .74, t1=1.2); s.done()
# 13 duree 303.9-325.8
s = sh(303.9, 325.8, tag="DURÉE"); s.world(**EARTH(1700, 1000, 280))
lab(s, 304.0, "COMBIEN DE TEMPS ?", .1, .4, 48, "yellow", 2)
ctr(s, 307.9, "MISSION NOMINALE (PAGE ESA)", 4.5, "ans", .24, dec=1, t1=1.2); ctr(s, 310.0, "CAPACITÉ MAXIMALE", 8.5, "ans", .38, dec=1, t1=1.2)
lab(s, 312.8, "AUTRE PAGE : 4 ANS APRÈS 3 MOIS DE MISE EN SERVICE", .55, .4, 32, "yellow", 4.4); stp(s, 317.7, "PAS PRÉSENTÉ PAREIL", .3, .7, 50, "red", -.04, 3.0)
s.add(321.3, type="big", text="≈ 4 À 5 ANS PRÉVUS", size=64, x=.4, y=.84, tone="yellow", dur=4.4); s.done()
# 14 oscillations 325.8-360.7
s = sh(325.8, 360.7, tag="OSCILLATIONS", date="ÂGE"); s.world(**SUN(1550, 560, 260))
s.add(328.2, type="big", text="LES OSCILLATIONS D'ÉTOILES", size=60, x=.4, y=.14, dur=3.4)
lab(s, 330.1, "LES ÉTOILES VIBRENT, COMME UNE CLOCHE", .3, .4, 38, dur=5.0); pill(s, 336.1, "TAILLE DE L'ÉTOILE", .44, size=38); pill(s, 338.6, "MASSE", .53, size=38); pill(s, 340.4, "ÂGE", .62, "r", size=38)
stp(s, 343.1, "ASTÉROSISMOLOGIE", .3, .78, 60, "yellow", -.04, 3.8)
s.add(347.0, type="big", text="ÂGE DE LA PLANÈTE = ÂGE DE SON ÉTOILE", size=48, x=.4, y=.9, tone="yellow", dur=7.5); s.done()
# 15 masse 360.7-382.4
s = sh(360.7, 382.4, tag="TAILLE + MASSE"); s.world(**EARTH(1700, 1000, 280))
lab(s, 360.8, "PLATO MESURE LA TAILLE", .1, .4, 46, "yellow", 3.4); pill(s, 365.1, "TÉLESCOPES AU SOL : LA MASSE", .24, size=40)
pill(s, 369.8, "TAILLE + MASSE = DENSITÉ", .36, size=40); pill(s, 372.6, "ROCHEUX · GAZEUX · AQUATIQUE", .48, "r", size=40)
lab(s, 376.0, "L'ATMOSPHÈRE : D'AUTRES INSTRUMENTS", .64, .4, 40, dur=2.6); pill(s, 378.7, "JAMES WEBB · TRÈS GRAND TÉLESCOPE EUROPÉEN", .76, size=36); s.done()
# 16 statut 382.4-405.3
s = sh(382.4, 405.3, date="2027", tag="STATUT"); s.world(**EARTH(1700, 1000, 280))
lab(s, 382.6, "PAGE DE SUIVI ESA · 22 OCT. 2026", .1, .4, 40, "yellow", 4)
pill(s, 385.0, "ESSAIS MÉCANIQUES · FIN 2025", .24, size=38); pill(s, 390.0, "ESSAIS D'ENVIRONNEMENT · JUILLET 2026", .34, size=38)
pill(s, 395.6, "TRANSFERT À KOUROU · DÉC. 2026 – JAN. 2027", .46, "r", size=36); s.add(402.1, type="big", text="LANCEMENT : AVRIL 2027", size=70, x=.4, y=.7, tone="yellow", dur=3.2); s.done()
# 17 a verifier 405.3-436.9
s = sh(405.3, 436.9, tag="À VÉRIFIER"); s.world(**EARTH(1700, 1000, 280))
stp(s, 405.3, "À VÉRIFIER", .3, .14, 90, "yellow", -.05, 3.0)
lab(s, 407.0, "CE CALENDRIER A DÉJÀ BOUGÉ", .28, .4, 42, dur=3.0); pill(s, 408.9, "FIN 2026 (IL Y A UN AN)", .4, size=38); pill(s, 411.8, "JANVIER – MARS 2027 (AUTRE PAGE ESA)", .5, size=36); pill(s, 416.1, "DÉBUT 2027 · PROBABLEMENT AVRIL", .6, "r", size=38)
lab(s, 421.9, "LANCEUR : ARIANE 6 (ANNONCES PLUS ANCIENNES)", .75, .4, 34, dur=5.2); lab(s, 427.8, "≈ 200 000 ÉTOILES : NON RECOUPÉ", .85, .4, 36, "yellow", 6.5); s.done()
# 18 limites 436.9-460.3
s = sh(436.9, 460.3, tag="LIMITES"); s.world(**EARTH(1700, 1000, 280))
lab(s, 437.0, "CE QUE PLATO NE FERA PAS", .1, .4, 52, "yellow", 2.4)
pill(s, 439.8, "PAS DE PHOTO D'UNE PLANÈTE", .24, "r", size=40); pill(s, 441.8, "PAS DE PREUVE DE VIE", .34, "r", size=40); pill(s, 443.5, "PAS DE JUMELLE GARANTIE", .44, "r", size=40)
lab(s, 446.4, "ÇA DÉPEND DE CE QUI EXISTE", .56, .4, 38, dur=2.8); s.add(449.3, type="big", text="UN CATALOGUE DE CANDIDATS", size=62, x=.4, y=.7, tone="yellow", dur=4.5); lab(s, 454.0, "TAILLE · MASSE · ÂGE", .86, .4, 46, "green", 4.0); s.done()
# 19 resume 460.3-476.3
s = sh(460.3, 476.3, tag="RÉSUMÉ"); s.world(**SUN(1550, 560, 220))
lab(s, 460.4, "PLATO EN BREF", .08, .4, 52, "yellow", 2.2)
pill(s, 462.0, "26 CAMÉRAS", .2, size=40); pill(s, 463.6, "PLUS DE 2 000 DEG² DE CIEL", .3, size=40); pill(s, 465.4, "DERRIÈRE LA TERRE (L2)", .4, size=40); pill(s, 467.2, "PLUSIEURS ANNÉES DE REGARD CONTINU", .5, size=38)
s.add(468.9, type="big", text="PLANÈTES DE LA TAILLE DE LA TERRE", size=48, x=.4, y=.7, dur=4); s.add(472.5, type="big", text="+ L'ÂGE DE LEUR ÉTOILE", size=48, x=.4, y=.82, tone="yellow", dur=3.6); s.done()
# 20 verite 476.3-487.0
s = sh(476.3, 487.0); s.world(**EARTH(1450, 560, 300)); s.world(type="astronaut", x=800, y=800, s=70, vx=-10, rot=.3)
s.add(476.5, type="big", text="PAS ENCORE DE SECONDE TERRE", size=64, x=.5, y=.2, dur=4.0); lab(s, 480.0, "MAIS ON SAIT ENFIN COMMENT LA CHERCHER", .38, .4, 44, "yellow", 3.6); lab(s, 482.8, "LONGTEMPS · ÉTOILES BRILLANTES · AVEC LEUR ÂGE", .55, .4, 38, dur=4.0); s.done()
# 21 fin
last = 501.01 + 0.8
s = sh(487.0, 496.7, cam={"zoomFrom": 1.1, "zoomTo": 1.0}); s.world(**EARTH(1450, 560, 300))
lab(s, 487.2, "ta première question sur une seconde Terre ?", .12, .4, 52, "yellow", 6); lab(s, 495.0, "dis-le en commentaire", .9, .4, 62, dur=1.6); s.done()
s = sh(496.7, 501.01, cam={"zoomFrom": 1.0, "zoomTo": 1.04}, trans="fade"); s.world(**EARTH(960, 960, 100))
s.add(496.7, type="endcard", text="MERCI D'AVOIR REGARDÉ", ask="TA 1RE QUESTION SUR UNE SECONDE TERRE ?"); s.done(last)
json.dump({"width": W, "height": H, "fps": 30, "shots": S}, open("scene.json", "w"), indent=1, ensure_ascii=False)
print(len(S), "shots, ends", S[-1]["end"])
for i in range(1, len(S)):
    assert abs(S[i]["start"] - S[i-1]["end"]) < .02, (i, S[i-1]["end"], S[i]["start"])
