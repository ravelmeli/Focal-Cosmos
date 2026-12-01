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
# 1 hook
s = sh(0, 6.0, cam={"zoomFrom": 1, "zoomTo": 1.1, "fx": .65}); s.world(**EARTH(1450, 560, 300)); s.world(type="sun", x=100, y=950, r=40); s.world(type="astronaut", x=800, y=640, s=70, vx=14, rot=.3)
s.add(.3, type="title", text="BILAN 2026", sub="L'ANNÉE SPATIALE", dur=2.8)
lab(s, .6, "l'année la plus spectaculaire depuis des décennies ?", .9, .5, 44, dur=4.5); s.done()
# 2 faux
s = sh(6.0, 14.6); s.world(**EARTH(1500, 560, 280))
stp(s, 6.0, "FAUX", .35, .22, 170, dur=2.2); lab(s, 6.8, "pas pour la raison que tu crois", .45, .35, 52, "yellow", 3)
lab(s, 9.2, "presque rien n'est une arrivée", .62, .35, 50, dur=3.4); s.add(13.0, type="big", text="TOUT EST UNE ÉTAPE", size=100, x=.35, y=.82, tone="yellow", dur=1.7); s.done()
# 3 promesse
s = sh(14.6, 35.1); s.world(**EARTH(1600, 700, 220))
lab(s, 14.8, "le bilan de l'année spatiale", .08, .4, 56, "yellow", 4)
s.add(19.0, type="options", title="AU PROGRAMME EN 2026", sc=1.5, x=.04, y=.22, items=[
 {"text": "UN RETOUR AUTOUR DE LA LUNE", "at": 20.3 - 14.6}, {"text": "UN TÉLESCOPE GÉANT LANCÉ", "at": 23.0 - 14.6}, {"text": "UNE FUSÉE RATTRAPÉE PAR SA TOUR", "at": 25.6 - 14.6},
 {"text": "UNE SONDE SUR L'ASTÉROÏDE QU'ON A FRAPPÉ", "at": 28.0 - 14.6}, {"text": "UN VAISSEAU NUCLÉAIRE POUR MARS", "at": 30.6 - 14.6}, {"text": "ET CE QUI NOUS ATTEND EN 2027", "at": 32.8 - 14.6}], dur=16.0); s.done()
# 4 regle
s = sh(35.1, 44.7); s.world(**EARTH(1600, 700, 220))
lab(s, 35.2, "UNE RÈGLE À RETENIR", .12, .4, 58, "yellow", 8)
s.add(38.1, type="big", text="UN ÉVÉNEMENT SPATIAL", size=90, x=.4, y=.38, dur=6); lab(s, 39.4, "N'EST PAS UNE ARRIVÉE", .55, .4, 60, "red", 4.6)
s.add(40.8, type="big", text="C'EST UNE ÉTAPE", size=110, x=.4, y=.75, tone="yellow", dur=3.6); s.done()
# 5 fevrier
s = sh(44.7, 79.3, date="27 FÉV."); s.world(**PL("moon", 1500, 700, 260)); s.world(**EARTH(300, 300, 70))
lab(s, 44.8, "PREMIÈRE ÉTAPE · FÉVRIER", .1, .4, 54, "yellow", 2.2); stp(s, 46.7, "CHANGEMENT DE PLAN", .35, .3, 70, dur=4.5)
lab(s, 51.4, "ARTEMIS III DEVAIT ÊTRE LE RETOUR SUR LA LUNE", .45, .4, 40, dur=4.6)
pill(s, 56.2, "CONSEILLERS DE SÉCURITÉ : RISQUES SUR L'ATTERRISSEUR", .55, "r", size=36)
s.add(63.5, type="options", title="LE GRAND SAUT EN DEUX MARCHES", sc=1.3, x=.04, y=.66, items=[
 {"text": "ARTEMIS III · 2027 · TEST EN ORBITE TERRESTRE", "at": 66.9 - 63.5}, {"text": "ARTEMIS IV · DÉBUT 2028 · ALUNISSAGE", "at": 70.7 - 63.5}], dur=13.5)
stp(s, 77.4, "TESTER AVANT DE SE POSER", .72, .35, 50, "yellow", -.04, 1.9); s.done()
# 6 avril
s = sh(79.3, 95.8, date="1ER AVRIL", tag="ARTEMIS II"); s.world(**PL("moon", 1650, 900, 260))
lab(s, 79.5, "DEUXIÈME ÉTAPE · AVRIL", .08, .4, 50, "yellow", 1.8)
ev(s, 81.3, "launch.jpg", "NASA/MAF · Michael DeMocker", "ARTEMIS II · DÉCOLLAGE · 1ER AVRIL 2026", .6, .5, 1000, 667, 14.0, .06)
ctr(s, 83.0, "ASTRONAUTES À BORD", 4, "", .22, t1=.8); lab(s, 84.5, "CAPSULE ORION · « INTEGRITY »", .5, .2, 36, dur=3)
pill(s, 88.2, "1ER VOL HABITÉ AUTOUR DE LA LUNE DEPUIS 1972", .62, "r", size=34); pill(s, 92.3, "1ER VOL HABITÉ DE SLS ET ORION", .74, size=34); s.done()
s = sh(95.8, 114.4, date="6 AVRIL", tag="ARTEMIS II"); s.world(**PL("moon", 1650, 900, 260))
ev(s, 96.3, "moon_flyby.jpg", "NASA/JSC", "ARTEMIS II · DERRIÈRE LA LUNE", .62, .5, 1000, 667, 17.5, .06)
ctr(s, 96.0, "DISTANCE DE LA SURFACE", 6500, "km", .2, t1=1.4); s.add(101.2, type="timer", label="SANS CONTACT AVEC LA TERRE", to=2400, x=.04, y=.4, t1=2.6)
ctr(s, 104.8, "DISTANCE MAXIMALE DE LA TERRE", 406771, "km", .62, t1=3.0); lab(s, 110.7, "PLUS LOIN QU'APOLLO 13 (1970)", .93, .3, 40, "yellow", 3.4); s.done()
s = sh(114.4, 131.2, date="10 AVRIL", tag="ARTEMIS II"); s.world(**PL("moon", 1650, 900, 260))
ev(s, 115.3, "eclipse.jpg", "NASA/JSC", "ÉCLIPSE DE SOLEIL VUE DEPUIS LA CAPSULE", .62, .5, 800, 600, 5.7, .05)
ev(s, 121.1, "splash.jpg", "NASA/KSC · Josh Valcarcel", "AMERRISSAGE · PACIFIQUE · LARGE DE SAN DIEGO", .62, .5, 560, 747, 5.0, .04)
lab(s, 115.4, "L'ÉQUIPAGE A PHOTOGRAPHIÉ UNE ÉCLIPSE", .3, .2, 34, "yellow", 4); stp(s, 124.9, "MISSION RÉUSSIE", .2, .5, 80, "green", -.06, 2.5)
lab(s, 126.3, "PAS EN ORBITE LUNAIRE · PAS POSÉE", .78, .25, 40, dur=3.6); stp(s, 130.1, "UNE ÉTAPE", .2, .9, 50, "yellow", -.04, 1.0); s.done()
# 7 aout Roman
s = sh(131.2, 148.9, date="30 AOÛT", tag="ROMAN"); s.world(**EARTH(1650, 950, 200))
lab(s, 131.4, "TROISIÈME ÉTAPE · AOÛT", .08, .4, 50, "yellow", 1.8)
ev(s, 133.4, "NHQ20260830_admin_0001.jpg", "NASA/KSC · John Kraus", "ROMAN · DÉCOLLAGE · FALCON HEAVY (SPACEX)", .66, .5, 540, 675, 15.0, .04)
lab(s, 137.5, "NANCY GRACE ROMAN", .4, .22, 52, dur=2.4); ctr(s, 139.9, "GALAXIES MESURÉES", 1, "milliard", .55, t1=1.2)
lab(s, 143.2, "LA GRAVITÉ COMME UNE LOUPE", .8, .22, 42, "yellow", 4.4); s.done()
s = sh(148.9, 164.1, date="L2", tag="ROMAN"); s.world(**EARTH(1650, 950, 200))
lab(s, 149.0, "LE POINT DE LAGRANGE L2", .1, .4, 54, "yellow", 2.4); ctr(s, 151.3, "DISTANCE DE LA TERRE", 1.5, "million de km", .25, dec=1, t1=2.4)
lab(s, 154.0, "LÀ OÙ SOLEIL ET TERRE S'ÉQUILIBRENT", .5, .25, 36, dur=3.3)
ev(s, 157.7, "NHQ20260830_admin_0004.jpg", "NASA/KSC · John Kraus", "FALCON HEAVY · PROPULSEURS LATÉRAUX RÉCUPÉRÉS", .66, .5, 900, 600, 6.4, .05)
pill(s, 157.7, "2 PROPULSEURS LATÉRAUX REVENUS", .65, size=34); pill(s, 161.4, "LE PROPULSEUR CENTRAL PERDU", .75, "r", size=34); s.done()
s = sh(164.1, 181.0, date="L2", tag="ROMAN"); s.world(**EARTH(1650, 950, 200))
ctr(s, 164.1, "VOYAGE VERS L2", 3, "mois", .15, t1=1.0); lab(s, 166.1, "DÉPLOIEMENT · CALIBRATION · TESTS", .35, .25, 38, dur=3)
ev(s, 166.0, "KSC-20260824-PH-SER02_0001.jpg", "NASA/KSC · Sydney Rohde", "ROMAN · SOUS LA COIFFE · 24 AOÛT", .66, .5, 560, 750, 13.5, .04)
lab(s, 169.4, "MI-SEPTEMBRE : IMAGES DE TEST, FLOUES", .6, .25, 34, dur=4.6); stp(s, 173.9, "PAS ENCORE MISE AU POINT", .2, .75, 44, "yellow", -.05, 2.2)
s.add(176.0, type="big", text="DÉBUT 2027 : LES VRAIES IMAGES", size=56, x=.25, y=.88, tone="yellow", dur=3.5); stp(s, 179.8, "UNE ÉTAPE", .2, .45, 50, "yellow", -.04, 1.2); s.done()
# 8 novembre Hera
s = sh(181.0, 195.4, date="NOVEMBRE"); s.world(**PL("moon", 1600, 700, 220))
lab(s, 181.1, "QUATRIÈME ÉTAPE · NOVEMBRE", .08, .4, 52, "yellow", 2.2); lab(s, 182.8, "ET LE MOIS EST CHARGÉ", .2, .4, 48, dur=1.8)
s.add(184.3, type="big", text="4 ÉTAPES SUR 7", size=130, x=.4, y=.5, tone="yellow", dur=3.4); lab(s, 188.2, "HERA · ESA · ARRIVE PRÈS DE DIDYMOS ET DIMORPHOS", .8, .4, 40, dur=6.4); s.done()
s = sh(195.4, 232.2, date="HERA", tag="HERA · DART"); s.world(**PL("moon", 1600, 700, 220))
ev(s, 195.5, "PIA25329.jpg", "NASA/JPL · illustration", "ILLUSTRATION · DART ET DIMORPHOS (2022)", .64, .45, 960, 540, 15.0, .05)
ctr(s, 199.6, "ORBITE DE DIMORPHOS RACCOURCIE DE", 33, "min", .25, t1=2.0); s.add(203.0, type="balance", left="PRÉVU : 7 MIN", right="RÉEL : 33 MIN", tilt=.35, x=.2, y=.7)
stp(s, 208.9, "COUP DE POUCE DES DÉBRIS", .65, .85, 44, "yellow", -.05, 2.4)
lab(s, 212.0, "POURQUOI FRAPPER UN ASTÉROÏDE ?", .1, .4, 50, "yellow", 3); pill(s, 215.5, "REPÉRER TÔT UN ASTÉROÏDE DANGEREUX POUR LE DÉVIER", .16, "r", size=34)
stp(s, 220.8, "1RE FOIS : ORBITE D'UN CORPS CÉLESTE MODIFIÉE", .5, .6, 40, "green", -.04, 6); lab(s, 228.0, "MAIS PERSONNE N'AVAIT VU LE RÉSULTAT DE PRÈS", .93, .5, 38, dur=3.3); s.done()
s = sh(232.2, 250.0, date="25 NOV.", tag="HERA"); s.world(**PL("moon", 1600, 700, 220))
lab(s, 232.4, "PREMIÈRES IMAGES DE PRÈS · D'APRÈS LA PRESSE SPÉCIALISÉE", .1, .4, 40, "yellow", 3)
pill(s, 235.5, "CRATÈRE GRAND COMME UN STADE", .25, "r"); pill(s, 238.4, "DES CENTAINES DE ROCHERS", .35); pill(s, 240.6, "DIMORPHOS SEMBLE TOURNER DE FAÇON CHAOTIQUE", .45, "r", size=34)
stp(s, 243.4, "À CONFIRMER", .72, .7, 60, "yellow", .05, 3); pill(s, 244.1, "DÉCEMBRE : HERA SE RAPPROCHE", .6); pill(s, 246.2, "JANVIER : 2 MINI-SATELLITES", .7, "r"); stp(s, 248.7, "UNE ÉTAPE", .4, .88, 50, "yellow", -.04, 1.2); s.done()
# 9 Starship
s = sh(250.0, 268.6, date="13–14 NOV.", tag="STARSHIP"); s.world(**EARTH(1650, 950, 250))
ev(s, 250.5, "hls_orbit.jpg", "NASA/MSFC · image courtesy SpaceX", "ILLUSTRATION · STARSHIP EN ORBITE (CONCEPT)", .62, .42, 900, 471, 12.0, .05)
ctr(s, 250.2, "VOL N°", 15, "", .12, t1=.8); ctr(s, 255.0, "SATELLITES STARLINK", 26, "", .3, t1=1.0); ctr(s, 259.0, "TOURS DE LA TERRE", 14, "", .48, t1=1.0)
s.add(263.0, type="you", x=1500, y=620, lx=1100, ly=900, text="LES BRAS DE LA TOUR", dur=4.5); stp(s, 266.0, "ATTRAPÉ", .35, .3, 120, "green", -.07, 2.5); s.done()
s = sh(268.6, 282.0, date="STARSHIP", tag="STARSHIP"); s.world(**EARTH(1650, 950, 250))
s.add(268.6, type="big", text="1RE FOIS", size=170, x=.4, y=.3, tone="yellow", dur=3.4); lab(s, 269.4, "UN ÉTAGE SUPÉRIEUR DE STARSHIP RATTRAPÉ", .5, .4, 40, dur=3)
lab(s, 272.4, "LE PROPULSEUR, LUI : PAS RATTRAPÉ", .12, .4, 48, "red", 2.4); s.add(274.9, type="loading", text="CAPTURE DU PROPULSEUR…", to=.6, t1=1.6, tone="red", x=.3, y=.65)
stp(s, 276.4, "ANNULÉE", .3, .78, 90, None, .06, 2.5); stp(s, 279.5, "UNE MOITIÉ RÉUSSIE", .5, .9, 50, "yellow", -.04, 2.5); s.done()
# 10 BepiColombo
s = sh(282.0, 320.7, date="21 NOV.", tag="BEPICOLOMBO"); s.world(**PL("mercury", 1650, 900, 260))
lab(s, 282.1, "BEPICOLOMBO · ESA ET JAXA · EN ORBITE AUTOUR DE MERCURE", .08, .4, 38, "yellow", 6)
ev(s, 283.0, "PIA19411.jpg", "NASA/JPL · MESSENGER", "MERCURE · PÔLE NORD · MESSENGER", .62, .4, 900, 490, 11.0, .05)
ctr(s, 289.2, "VOYAGE", 8, "ans", .22, t1=.8); pill(s, 291.0, "BUG LOGICIEL : POUSSÉE DE FREINAGE RACCOURCIE", .45, "r", size=34)
ctr(s, 294.2, "CHANGEMENT DE VITESSE OBTENU", 77, "%", .6, t1=1.6, x=.04); pill(s, 298.0, "ORBITE ≈ 75 H AU LIEU DE 58 H", .75, size=36)
stp(s, 303.7, "SÉPARATION INCHANGÉE : 9–10 DÉC.", .65, .7, 40, "green", -.04, 4.5); lab(s, 309.0, "MESURES : AU PRINTEMPS", .85, .65, 44, "yellow", 2.4)
lab(s, 312.4, "PREMIÈRE MISSION À 2 VAISSEAUX AUTOUR DE MERCURE", .93, .5, 38, dur=5.5); stp(s, 318.6, "UNE ÉTAPE, AVEC UN BUG", .3, .9, 44, "yellow", -.04, 2.0); s.done()
# 11 SR-1
s = sh(320.7, 342.5, date="FIN NOV.", tag="SR-1 FREEDOM"); s.world(**PL("mars", 1700, 950, 260)); s.world(type="rocket", x=300, y=300, s=120, rot=.7, vx=20, vy=15)
lab(s, 320.9, "LA NASA VERROUILLE L'ARCHITECTURE DE SR-1 FREEDOM", .08, .4, 40, "yellow", 6); lab(s, 324.0, "PROPULSION NUCLÉAIRE ÉLECTRIQUE · DESTINATION MARS", .18, .4, 36, dur=4)
pill(s, 329.0, "LANCEMENT VISÉ : FIN 2028", .3, "r", size=40)
ev(s, 331.6, "FSP.jpg", "NASA/GRC · Sara Lowthian-Hanna", "ESSAIS POUR UN RÉACTEUR À FISSION · NASA/GRC", .64, .55, 860, 573, 8.5, .05)
ctr(s, 331.6, "RÉACTEUR (MIT TECH. REVIEW)", 20, "kW minimum", .5, t1=1.4); stp(s, 337.0, "CALENDRIER TRÈS AMBITIEUX", .25, .78, 40, "yellow", -.04, 3.2); stp(s, 340.8, "UNE ÉTAPE", .15, .92, 44, "yellow", -.04, 1.5); s.done()
# 12 3I/ATLAS
s = sh(342.5, 373.1, date="ATLAS", tag="LE VISITEUR"); s.world(type="sun", x=300, y=700, r=60); s.world(**PL("moon", 1350, 480, 16)); s.world(**PL("moon", 1250, 520, 6))
lab(s, 342.6, "UNE HISTOIRE À PART · LE VISITEUR", .1, .4, 50, "yellow", 3.4)
lab(s, 346.7, "1ER JUILLET 2025 · TÉLESCOPE ATLAS", .25, .4, 44, dur=4.6); lab(s, 352.1, "LE 3E OBJET INTERSTELLAIRE CONNU", .35, .4, 50, "red", 4)
ctr(s, 356.7, "VITESSE À LA DÉCOUVERTE", 221000, "km/h", .5, t1=1.8); ctr(s, 360.3, "VITESSE AU PLUS PRÈS DU SOLEIL (FIN OCT. 2025)", 246000, "km/h", .67, t1=1.8)
pill(s, 363.0, "≈ 1,4 × LA DISTANCE TERRE-SOLEIL", .84, size=36); pill(s, 368.6, "NOYAU : 440 M À 5,5 KM (HUBBLE)", .93, "r", size=36); s.done()
s = sh(373.1, 393.0, date="ATLAS", tag="LE VISITEUR"); s.world(type="sun", x=300, y=700, r=60); s.world(**PL("moon", 1650, 380, 14))
stp(s, 373.1, "IL QUITTE LE SYSTÈME SOLAIRE", .4, .2, 60, "red", -.05, 3.5); lab(s, 377.1, "PRÈS DE JUPITER EN MARS 2026", .4, .4, 46, dur=1.6)
s.add(378.9, type="options", title="LES TÉLESCOPES L'ONT SUIVI", sc=1.3, x=.04, y=.5, items=[{"text": "HUBBLE", "at": 380.6 - 378.9}, {"text": "TESS · JANVIER", "at": 381.6 - 378.9}, {"text": "SPHEREx · FÉVRIER", "at": 382.8 - 378.9}], dur=8)
lab(s, 385.1, "GLACE D'EAU DANS SA CHEVELURE", .75, .4, 46, "yellow", 4); lab(s, 387.0, "FORMÉ DANS LES RÉGIONS FROIDES D'UN AUTRE SYSTÈME", .85, .4, 34, dur=2.8); stp(s, 390.3, "UNE ÉTAPE QU'ON NE REVERRA PAS", .5, .9, 40, "yellow", -.04, 2.3); s.done()
# 13 Moon Base
s = sh(393.0, 437.3, date="MOON BASE", tag="LA LUNE EN COULISSE"); s.world(**PL("moon", 1650, 950, 240))
lab(s, 393.1, "AUTRE HISTOIRE EN COULISSE : LA LUNE", .08, .4, 48, "yellow", 2.4)
ev(s, 395.7, "moonbase.jpg", "NASA/HQ · illustration", "MOON BASE · ILLUSTRATION (NASA)", .62, .45, 1000, 563, 40.0, .06)
pill(s, 398.4, "BASE LUNAIRE EN 3 PHASES · PÔLE SUD", .75, size=34); pill(s, 401.9, "BLUE MOON Mk 1 « ENDURANCE » · AUTOMNE 2026 AU PLUS TÔT", .83, "r", size=32)
ctr(s, 412.0, "MISSIONS CONFIÉES (DEPUIS 2018)", 14, "", .12, t1=.8); ctr(s, 413.8, "ENTREPRISES", 5, "", .3, t1=.8)
pill(s, 416.7, "MOONFALL · 4 DRONES AU PÔLE SUD", .5); lab(s, 426.0, "« MISSION PAR MISSION » · JARED ISAACMAN", .93, .35, 38, "yellow", 2.4)
pill(s, 428.8, "STARSHIP : CANDIDAT DE LA NASA POUR POSER LES ASTRONAUTES", .62, "r", size=32); stp(s, 436.0, "TOUT EST LIÉ", .15, .9, 50, "yellow", -.04, 1.0); s.done()
# 14 frise
s = sh(437.3, 457.6); s.world(**EARTH(1650, 560, 230))
lab(s, 437.4, "LA FRISE DE L'ANNÉE", .06, .4, 56, "yellow", 3)
rows = [(438.4, "FÉVRIER · LE PLAN D'ARTEMIS CHANGE", None), (441.3, "AVRIL · ARTEMIS II AUTOUR DE LA LUNE", "r"), (444.0, "AOÛT · ROMAN DÉCOLLE", None), (446.2, "DÉBUT NOVEMBRE · HERA ARRIVE", "r"), (448.0, "13–14 NOV. · STARSHIP RATTRAPÉ", None), (450.2, "21 NOV. · BEPICOLOMBO EN ORBITE", "r"), (452.9, "FIN NOV. · SR-1 FREEDOM PREND FORME", None)]
for i, (t, txt, tone) in enumerate(rows): pill(s, t, txt, .16 + i * .095, tone, size=40)
stp(s, 455.5, "7 ÉTAPES · UNE SEULE LOGIQUE", .72, .85, 44, "yellow", -.04, 2.1); s.done()
# 15 2027
s = sh(457.6, 483.1, date="2027"); s.world(**EARTH(1650, 700, 220))
lab(s, 457.7, "QU'EST-CE QUI NOUS ATTEND EN 2027 ?", .07, .4, 52, "yellow", 4)
s.add(462.0, type="options", title="2027 · AVEC LES RÉSERVES", sc=1.3, x=.04, y=.2, items=[
 {"text": "JANVIER · HERA LARGUE 2 MINI-SATELLITES", "at": 462.7 - 462.0}, {"text": "DÉBUT 2027 · ROMAN : 1RES IMAGES SCIENTIFIQUES", "at": 465.9 - 462.0},
 {"text": "PRINTEMPS · BEPICOLOMBO COMMENCE SES MESURES", "at": 469.6 - 462.0}, {"text": "MI-2027 (?) · ARTEMIS III, TEST EN ORBITE TERRESTRE", "at": 473.2 - 462.0}], dur=21)
pill(s, 478.0, "PAS CERTAIN : STARSHIP ET BLUE MOON PRÊTS À TEMPS ?", .8, "r", size=36); s.done()
s = sh(483.1, 499.6, date="2028"); s.world(**PL("moon", 1650, 700, 240))
s.add(483.2, type="options", title="2028", sc=1.5, x=.04, y=.25, items=[{"text": "DRAGONFLY · DRONE VERS TITAN (AU PLUS TÔT)", "at": 483.8 - 483.2}, {"text": "SR-1 FREEDOM · VERS MARS", "at": 488.1 - 483.2}, {"text": "ARTEMIS IV · DÉBUT 2028 · 1ER ALUNISSAGE HABITÉ", "at": 490.3 - 483.2}], dur=16)
lab(s, 494.5, "LE PREMIER DEPUIS PLUS DE 50 ANS", .8, .4, 48, "yellow", 2.4); s.done()
# 16 incertitudes
s = sh(499.6, 513.9); s.world(**EARTH(1650, 700, 220))
lab(s, 499.7, "CE QU'ON IGNORE ENCORE", .08, .4, 54, "yellow", 2.4)
s.add(500.0, type="options", title="3 INCERTITUDES À SURVEILLER", sc=1.4, x=.04, y=.25, items=[{"text": "LA DATE D'ARTEMIS III : MI- OU FIN 2027", "at": 0.6}, {"text": "STARSHIP ET BLUE MOON : PRÊTS À TEMPS ?", "at": 4.5}, {"text": "LE CALENDRIER DE SR-1 FREEDOM", "at": 9.0}], dur=13.9); s.done()
# 17 pari
s = sh(513.9, 544.0); s.world(**EARTH(1650, 700, 220))
lab(s, 514.0, "LE JEU DE LA SURVIE · VERSION PARI", .06, .4, 52, "yellow", 3)
s.add(517.0, type="options", title="UN ÉVÉNEMENT QUI ARRIVE À L'HEURE EN 2027 ?", sc=1.25, x=.04, y=.2, items=[{"text": "ARTEMIS III · MI-2027", "at": 521.0 - 517.0}, {"text": "ROMAN · PREMIÈRES IMAGES", "at": 525.8 - 517.0}, {"text": "HERA · MINI-SATELLITES EN JANVIER", "at": 530.5 - 517.0}], dur=26)
stp(s, 523.7, "RISQUÉ", .7, .4, 100, "red", -.06, 2.3); stp(s, 528.4, "PLUTÔT SOLIDE", .7, .55, 70, "green", .05, 2.2); stp(s, 534.5, "SOLIDE AUSSI", .7, .7, 70, "green", -.05, 2.0)
s.add(536.7, type="big", text="UNE MACHINE DÉJÀ DANS L'ESPACE TIENT MIEUX", size=48, x=.5, y=.9, tone="yellow", dur=6.5); s.done()
# 18 regle revue
s = sh(544.0, 576.5); s.world(**EARTH(1650, 600, 230))
lab(s, 544.1, "UN ÉVÉNEMENT SPATIAL N'EST PAS UNE ARRIVÉE, C'EST UNE ÉTAPE", .06, .4, 40, "yellow", 5)
s.add(549.0, type="options", title="CHAQUE ÉTAPE EN PRÉPARE UNE AUTRE", sc=1.2, x=.04, y=.15, items=[
 {"text": "ARTEMIS II  →  ARTEMIS III", "at": 549.4 - 549.0}, {"text": "ARTEMIS III  →  L'ALUNISSAGE", "at": 551.1 - 549.0}, {"text": "STARSHIP RATTRAPÉ  →  STARSHIP ATTERRISSEUR", "at": 553.3 - 549.0},
 {"text": "HERA  →  CE QUE DART A FAIT", "at": 556.3 - 549.0}, {"text": "ROMAN  →  UNE DÉCENNIE DE CARTOGRAPHIE", "at": 558.0 - 549.0}, {"text": "BEPICOLOMBO  →  UNE CARTE DE MERCURE", "at": 561.5 - 549.0}, {"text": "SR-1  →  MARS", "at": 563.9 - 549.0}], dur=27.5)
s.add(566.8, type="big", text="L'ANNÉE DES ÉTAPES EN PARALLÈLE", size=80, x=.5, y=.8, tone="yellow", dur=5.5); lab(s, 572.2, "ET C'EST CE QUI REND 2027 ET 2028 PASSIONNANTES", .93, .5, 36, dur=4.2); s.done()
# 19 fin
last = 585.3 + 0.8
s = sh(576.5, 581.9, cam={"zoomFrom": 1.1, "zoomTo": 1.0}); s.world(**EARTH(1450, 560, 300)); s.world(type="sun", x=100, y=950, r=40); s.world(type="astronaut", x=800, y=640, s=70, vx=-10, rot=.3)
lab(s, 576.7, "laquelle t'a le plus marqué cette année ?", .1, .4, 54, "yellow", 4); lab(s, 580.8, "dis-le en commentaire", .9, .4, 62, dur=1.0); s.done()
s = sh(581.9, 585.3, cam={"zoomFrom": 1.0, "zoomTo": 1.04}, trans="fade"); s.world(**EARTH(960, 960, 100))
s.add(581.9, type="endcard", text="MERCI D'AVOIR REGARDÉ", ask="QUELLE ÉTAPE T'A LE PLUS MARQUÉ ?"); s.done(last)
json.dump({"width": W, "height": H, "fps": 30, "shots": S}, open("scene.json", "w"), indent=1, ensure_ascii=False)
print(len(S), "shots, ends", S[-1]["end"])
for i in range(1, len(S)):
    assert abs(S[i]["start"] - S[i-1]["end"]) < .02, (i, S[i-1]["end"], S[i]["start"])
