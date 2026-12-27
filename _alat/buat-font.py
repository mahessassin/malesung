# Membuat font "Pinawetengan" untuk aksara Malesung (Minahasa, Sulawesi Utara).
# Aksara ini belum ada di Unicode. Huruf disimpan di Private Use Area U+E240–U+E2AF (tidak bertabrakan dengan
# Tambo Alam U+E000, Adil Talino U+E100, Lut Tawar U+E140, Nunusaku U+E180, Batang Ai U+E1C0, Pesagi U+E200).
#
# Bentuk huruf digambar sendiri dengan goresan, berdasarkan:
#  - "Aksara Malesung: Sebuah Pedoman Singkat" (PDF, penulis tidak disebut): tabel Abadaga (76 huruf), huruf
#    Ruangapulu dan Niawesang, serta huruf turunan F J Q V W X Z (huruf asal + titik/garis).
#  - Christopher Miller (2011), Unicode Technical Note #35, Tabel 19, yang menggambar ulang tabel aksara dalam
#    H. M. Taulu (1980), "Sejarah terciptanya Watu Pinawetengan dan piagam-piagamnya". Dipakai untuk membedakan
#    suku kata yang di PDF bentuknya kembar (BA/BE/BO, GA/GE/GO, KA/KE/KO, KI/KU, MO, LO, SE, CE).
#  - HA/HE dibedakan dengan titik (prinsip pembeda titik/garis dari PDF); tanda mati (garis bawah) tambahan font ini.
#
# Susunan kode:
#   E240–E244  vokal Abadaga A E I O U
#   E245–E28A  suku kata Abadaga: E245 + 5*konsonan + vokal, konsonan B D G H K M N P R S T L Y C, vokal A E I O U
#   E28B       NG (Abadaga)
#   E28C       tanda mati (tanda gabung di bawah, dipakai setelah suku kata -E)
#   E290–E2A9  huruf Niawesang A–Z, E2AA NG
# Jalankan: fontforge -lang=py -script _alat/buat-font.py
import fontforge, os, json

AKAR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
TEBAL = 56
SISI = 55

f = fontforge.font()
f.encoding = 'UnicodeFull'
f.fontname, f.familyname, f.fullname = 'Pinawetengan-Regular', 'Pinawetengan', 'Pinawetengan Regular'
f.copyright = 'Copyright 2026 Mahesa Muhammad Elba. Licensed under the SIL Open Font License 1.1.'
f.version = '0.1'
f.em = 1000
f.ascent, f.descent = 900, 300
f.os2_winascent, f.os2_windescent = 960, 320
f.hhea_ascent, f.hhea_descent = 960, -320
f.os2_typoascent, f.os2_typodescent, f.os2_typolinegap = 900, -300, 0


def C(*p):
    return ('c',) + p


def cermin(jalur, lebar=340):
    hasil = []
    for gores in jalur:
        g2 = []
        for t in gores:
            if t[0] == 'c':
                g2.append(('c', lebar - t[1], t[2], lebar - t[3], t[4], lebar - t[5], t[6]))
            else:
                g2.append((lebar - t[0], t[1]))
        hasil.append(g2)
    return hasil


# ---------- bentuk dasar ----------
U_BULAT = [(60, 470), (60, 170), C(60, 50, 250, 50, 250, 170), (250, 470)]
SEGI_P = [(60, 470), (260, 470), (260, 40), (60, 40)]                      # ⊐
P_TERBUKA = [(60, 470), (260, 470), (260, 160), C(260, 70, 210, 40, 80, 40)]  # ᒣ
TIGA_ATAS = [(70, 470), (260, 470), (150, 320), (265, 225), (175, 40), (60, 25)]
SA = [(90, 480), (250, 410), (130, 340), (270, 270), (95, -30)]
EPS = [(270, 450), C(150, 510, 60, 410, 100, 330), C(120, 290, 160, 270, 200, 260),
       C(80, 250, 40, 170, 70, 100), C(100, 20, 220, 20, 275, 70)]
DUA = [(60, 400), C(80, 490, 250, 490, 250, 380), (60, 40), (290, 40)]
DUA_BALIK = [(50, 430), C(100, 500, 250, 490, 250, 395), C(250, 330, 180, 305, 100, 285), (275, 40)]
HA = [(60, 470), (60, 30), (260, 470), (260, 30)]
KE = [[(110, 490), (95, 320), (230, 320), (230, 40)], [(40, 40), (310, 40)]]
NE = [(220, 480), (90, 280), (90, 40), (275, 40)]
RE = [(50, 30), C(140, 140, 190, 300, 190, 480), (275, 375)]
TE = [(225, 495), (85, 255), (250, 250), (145, 5)]
ME = [(90, 480), (90, 290), (290, 250), (70, 40)]
LI = [[(60, 410), (290, 495)], [(180, 455), (120, 30)]]
YE = [(0, 470), (60, 470), (60, 170), C(60, 50, 250, 50, 250, 170), (250, 470)]
CA = [[(50, 470), (50, 40), (280, 40), (280, 470)], [(165, 40), (165, 470)]]
DE = [[(290, 470), (90, 470), (90, 40)], [(20, 40), (300, 40)]]
B_HURUF = [(110, 470), (45, 35), (300, 35), (265, 470)]
O_ABADAGA = [(225, 490), C(120, 470, 50, 330, 50, 200), C(50, 40, 250, -20, 290, 190)]


def plus(x, y, r=45):
    return [[(x - r, y), (x + r, y)], [(x, y - r), (x, y + r)]]


VOKAL = {
    'A': ([[(60, 470), (270, 470), (270, 40), (110, 40)]], []),
    'E': ([[(70, 0), (215, 500)], [(145, 250), (300, 250)]], []),
    'I': ([[(100, 500), (280, 0)], [(20, 255), (185, 255)]], []),
    'O': ([O_ABADAGA], []),
    'U': (cermin([O_ABADAGA]), []),
}

# baris konsonan: tiap baris 5 bentuk A E I O U, masing-masing (goresan, titik)
SUKU = {
    'B': [([[(190, 510), (40, 30), (300, 30), (135, 345)]], []),                 # BA: Miller (sisi kiri melewati puncak)
          ([[(110, 450), (230, 450), (310, 30), (30, 30), (110, 450)]], []),      # BE: trapesium tertutup (Miller)
          ([[(50, 480), (60, 30), (290, 30), (280, 480)]], []),                    # BI: PDF
          ([[(170, 480), (40, 30), (300, 30), (170, 480)]], []),                   # BO: segitiga (PDF, Miller)
          ([[(110, 480), (60, 30), (290, 30), (270, 250)]], [(195, 200, 34)])],    # BU: PDF
    'D': [([[(150, 470), (60, 470), (60, 30), (280, 30)]], []),
          (DE, []),
          ([[(60, 490), (60, 30), (240, 30)], [(225, 470), (130, 375)]], []),
          ([[(250, 480), (60, 430), (60, 30)], [(60, 260), (265, 30)]], []),
          ([[(70, 30), (60, 470), (260, 470), (240, 385)]], [])],
    'G': [([DUA_BALIK], []),                                                      # GA: PDF
          ([DUA_BALIK], [(105, 395, 34)]),                                        # GE: bertitik (huruf G PDF)
          ([DUA, [(40, 480), (95, 405)]], []),                                    # GI: PDF
          ([[(60, 400), C(80, 490, 250, 490, 250, 380), (60, 40), (250, 40), (285, 140)]], []),  # GO: Miller
          ([DUA], [])],                                                           # GU: PDF
    'H': [([HA], []),
          ([HA], [(130, 375, 34)]),                                               # HE: titik di atas
          ([HA], [(195, 115, 34)]),                                               # HI: titik di bawah (PDF)
          ([[(130, 470), (130, 30), (320, 470), (320, 30)], [(40, 30), (40, 470)]], []),
          ([HA, [(345, 30), (345, 470)]], [])],
    'K': [([[(70, 400), (90, 470), (250, 470), (60, 40), (300, 40)]], []),        # KA: Miller
          (KE, []),                                                               # KE: PDF
          ([[(60, 480), (140, 420), (130, 40), (290, 40), (290, 150)]], []),      # KI: PDF
          ([[(60, 470), (260, 470), (60, 40), (280, 40)], [(90, 255), (235, 255)]], []),  # KO: Miller
          ([TIGA_ATAS], [])],                                                     # KU: Miller
    'M': [([[(270, 460), (60, 280), (270, 40)]], []),
          ([ME], []),
          ([[(260, 420), C(220, 490, 70, 490, 70, 380), C(70, 270, 270, 250, 270, 130), C(270, 10, 100, 10, 60, 80)]], []),
          ([[(50, 30), (230, 480), (275, 30)], [(105, 200), (265, 200)]], []),     # MO: Miller
          ([[(60, 30), (60, 470), (270, 30), (270, 470)]], [])],
    'N': [([[(240, 480), (110, 370), (230, 250), (90, 140), (230, 30)]], []),
          ([NE], []),
          ([[(280, 470), (170, 470), (80, 300), C(60, 200, 120, 40, 265, 40)]], []),
          ([EPS], []),
          ([EPS, [(150, 260), (310, 260)]], [])],
    'P': [([P_TERBUKA], []),
          ([SEGI_P], [(160, 255, 34)]),
          ([[(50, 400), (250, 400), (250, 150), C(250, 60, 190, 30, 80, 40)]], [(150, 505, 34)]),
          ([P_TERBUKA], [(160, 270, 34)]),
          ([[(30, 470), (310, 470)], [(230, 470), (230, 160), C(230, 70, 170, 40, 60, 40)]], [])],
    'R': [([[(260, 480), C(240, 250, 160, 90, 50, 30)]], []),
          ([RE], []),
          ([SEGI_P] + plus(160, 255), []),
          ([[(80, 470), (115, 365)], [(265, 480), C(250, 250, 170, 90, 60, 30)]], []),
          ([RE], [(250, 200, 34)])],
    'S': [([SA], []),
          ([[(110, 480), (260, 420), (130, 340), (110, 480)], [(130, 340), (270, 270), (95, -30)]], []),  # SE: Miller
          ([[(245, 480), (110, 270), (240, 245), (80, 0)]], []),
          ([[(250, 470), (70, 340), (270, 220), (90, 40)], [(170, 280), (320, 280)]], []),
          ([[(40, 330), (160, 470), (130, 320), (290, 20)]], [])],
    'T': [([[(240, 480), (60, 40), (290, 40)]], []),
          ([TE], []),
          ([[(160, 480), (60, 270), (190, 270), (270, 30)]], []),
          ([[(80, 480), (230, 240), (60, 40), (290, 40)]], []),
          ([[(130, 480), (60, 40), (270, 40), (290, 200)]], [])],
    'L': [([[(50, 30), (170, 450), (260, 330)]], []),
          ([[(70, 480), (160, 260), (50, 30)], [(160, 260), (300, 260)]], []),
          (LI, []),
          ([[(120, 30), (170, 460), (300, 480)]], []),                             # LO: Miller
          ([[(60, 410), (290, 495), (280, 400)], [(180, 455), (120, 30)]], [])],
    'Y': [([U_BULAT + [(330, 470)]], []),
          ([YE], []),
          ([U_BULAT[:-1] + [(250, 350)], [(250, 350), (315, 430)]], []),
          ([[(50, 470), (160, 30), (270, 470)]], [(160, 340, 34)]),
          ([[(60, 470), (60, 170), C(60, 50, 250, 50, 250, 170)], [(250, 470), (250, -120)]], [])],   # YU: lengan kanan turun
    'C': [(CA, []),
          ([[(50, 470), (50, 40), (280, 40), (280, 470)], [(165, 40), (165, 250)]], []),  # CE: Miller
          ([[(270, 460), C(120, 500, 50, 380, 50, 250), C(50, 90, 150, 20, 270, 40), (270, 230), (160, 230)],
            [(215, 165), (215, 295)]], []),
          ([[(60, 470), (60, 40), (260, 40), (260, 470)]], [(160, 290, 34)]),
          ([[(40, 470), (165, 30), (290, 470)], [(90, 310), (240, 310)]], [])],
}
KONSONAN = 'BDGHKMNPRSTLYC'
NG = ([[(50, 310), (50, 400), (250, 400), (250, 100), C(250, 20, 190, 0, 80, 10)]], [(150, 505, 34)])

# Niawesang: huruf = bentuk -E Abadaga, kecuali B, L, O, U, Y yang punya bentuk sendiri di PDF
P_HURUF = (SEGI_P, (160, 255, 34))
NIAWESANG = {
    'A': VOKAL['A'], 'E': VOKAL['E'], 'I': VOKAL['I'],
    'O': ([[(90, 420), (60, 40), (270, 40), (310, 480)]], []),
    'U': ([[(60, 480), (60, 40), (270, 40), (280, 300)]], []),
    'B': ([B_HURUF], []), 'W': ([B_HURUF, [(10, 470), (90, 470)]], []),
    'C': (CA, []), 'D': (DE, []),
    'G': ([DUA_BALIK], [(105, 395, 34)]), 'J': ([DUA_BALIK, [(270, 470), (330, 470)]], [(105, 395, 34)]),
    'H': ([HA], []),
    'K': (KE, []), 'Q': (KE + [[(20, 400), (95, 400)]], []), 'X': (KE + [[(175, 40), (175, -70)]], []),
    'L': (LI, []), 'M': ([ME], []), 'N': ([NE], []),
    'P': ([SEGI_P], [(160, 255, 34)]), 'F': ([SEGI_P, [(260, 255), (340, 255)]], [(160, 255, 34)]),
    'V': ([SEGI_P, [(160, 40), (160, -70)]], [(160, 255, 34)]),
    'R': ([RE], []), 'S': ([SA], []), 'Z': ([SA, [(30, 200), (150, 200)]], []),
    'T': ([TE], []), 'Y': ([YE], []),
}


def gambar(g, jalur):
    pen = g.glyphPen()
    for gores in jalur:
        x0, y0 = gores[0]; pen.moveTo((x0, y0))
        for t in gores[1:]:
            if t[0] == 'c': pen.curveTo((t[1], t[2]), (t[3], t[4]), (t[5], t[6]))
            else: pen.lineTo(t)
        pen.endPath()
    pen = None
    g.stroke('circular', TEBAL, 'butt', 'round')
    g.removeOverlap()


def titik(g, x, y, r):
    pen = g.glyphPen(replace=False); k = r * 0.5523
    pen.moveTo((x, y + r)); pen.curveTo((x + k, y + r), (x + r, y + k), (x + r, y)); pen.curveTo((x + r, y - k), (x + k, y - r), (x, y - r))
    pen.curveTo((x - k, y - r), (x - r, y - k), (x - r, y)); pen.curveTo((x - r, y + k), (x - k, y + r), (x, y + r)); pen.closePath()
    pen = None


f.addLookup('tanda', 'gpos_mark2base', (), (('mark', (('DFLT', ('dflt',)),)),))
f.addLookupSubtable('tanda', 'tanda-1')
f.addAnchorClass('tanda-1', 'bawah')


def buat(kode, nama, bentuk, dasar=False):
    jalur, titik_ = bentuk
    g = f.createChar(kode, nama)
    gambar(g, jalur)
    for x, y, r in titik_:
        titik(g, x, y, r)
    if titik_: g.removeOverlap()
    g.left_side_bearing = SISI; g.right_side_bearing = SISI
    if dasar:
        g.addAnchorPoint('bawah', 'base', g.width / 2, -40)
    return g


for i, v in enumerate('AEIOU'):
    buat(0xE240 + i, 'ab.' + v.lower(), VOKAL[v], True)
for ci, k in enumerate(KONSONAN):
    for vi, v in enumerate('AEIOU'):
        buat(0xE245 + ci * 5 + vi, 'ab.' + (k + v).lower(), SUKU[k][vi], True)
buat(0xE28B, 'ab.ng', NG, True)
# tanda mati: garis pendek di bawah huruf
m = f.createChar(0xE28C, 'ab.mati')
gambar(m, [[(-70, -150), (70, -150)]])
m.width = 0
m.addAnchorPoint('bawah', 'mark', 0, -40)
for i, h in enumerate('ABCDEFGHIJKLMNOPQRSTUVWXYZ'):
    buat(0xE290 + i, 'nw.' + h.lower(), NIAWESANG[h])
buat(0xE2AA, 'nw.ng', NG)

sp = f.createChar(0x20, 'space'); sp.width = 300
nb = f.createChar(0xA0, 'nbspace'); nb.width = 300

json.dump({'%04X' % g.unicode: g.width for g in f.glyphs() if g.unicode > 0}, open(os.path.join(AKAR, '_alat', 'lebar.json'), 'w'))
os.makedirs(os.path.join(AKAR, 'fonts'), exist_ok=True)
f.generate(os.path.join(AKAR, 'fonts', 'Pinawetengan-Regular.ttf'))
f.generate(os.path.join(AKAR, 'fonts', 'Pinawetengan-Regular.woff2'))
print('selesai', len([g for g in f.glyphs() if g.isWorthOutputting()]), 'glif')
