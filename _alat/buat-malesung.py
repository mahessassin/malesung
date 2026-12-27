# Bangun ~/alih-aksara-malesung/index.html dari halaman Jawa (mengikuti buat-gayo.py)
# Aksara Malesung (Minahasa) belum ada di Unicode: ditulis di Area Penggunaan Pribadi U+E240–U+E2AF
# dan ditampilkan dengan font Pinawetengan. Ada tiga sistem: Niawesang (bawaan), Ruangapulu, dan Abadaga.
import json, re, subprocess, html, os, math

SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-jawa', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'index.html')
MESIN = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'transliterasi.js'))
LEBAR = json.load(open(os.path.join(os.path.dirname(__file__), 'lebar.json')))
s = open(SUMBER).read()
# Buang bagian khusus Jawa (pangrangkep, tanda hiasan) yang ditandai JAWA-SAJA
s = re.sub(r'(?m)^[ \t]*(?:<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/)\n|<!-- JAWA-SAJA -->.*?<!-- /JAWA-SAJA -->|/\* JAWA-SAJA \*/.*?/\* /JAWA-SAJA \*/', '', s, flags=re.S)
# Penanda versi dari halaman Jawa dibuang; versi.py memberi penanda baru untuk berkas repo ini
s = re.sub(r'((?:fonts/[\w.-]+\.woff2|transliterasi\.js))\?v=[0-9a-f]+', r'\1', s)


def ml(*teks, sistem='niawesang'):
    js = 'const K=require(%s);console.log(JSON.stringify(%s.map(t=>K.alihAksara(t,{sistem:%s}))))' % (json.dumps(MESIN), json.dumps(list(teks)), json.dumps(sistem))
    return json.loads(subprocess.check_output(['node', '-e', js]))


def ab(*teks):
    return ml(*teks, sistem='abadaga')


def rp(*teks):
    return ml(*teks, sistem='ruangapulu')


def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:120])
    s = s.replace(a, b)


def potong(awal, akhir, baru, ikut_akhir=True):
    """Ganti dari awal sampai akhir (akhir ikut diganti bila ikut_akhir)."""
    global s
    i = s.index(awal); j = s.index(akhir, i)
    if ikut_akhir: j += len(akhir)
    s = s[:i] + baru + s[j:]


def lebar_em(t):
    return sum(LEBAR.get('%04X' % ord(c), 600) for c in t) / 1000


(SALAM, JUDUL, TERIMA, KATA_A, NIA_A, RUANG_A, ABA_A, TANYA_A, GAMBAR_A) = ml(
    'Tabea', 'Malesung', 'Terima kasih', 'Minahasa', 'Niawesang', 'Ruangapulu', 'Abadaga', 'Tanya jawab', 'Gambar')
(C_MALESUNG, C_MINAHASA, C_FORK, C_JAM, C_NG) = ml('Malesung', 'Minahasa', 'Fork', 'Jam', 'ngaran')
(A_MALESUNG, A_MINAHASA, A_TONTEMBOAN, A_TOMOHON, A_MATI) = ab('Malesung', 'Minahasa', 'Tontemboan', 'Tomohon', 'Manado')
(R_FORK, R_JAM, R_ZEBRA) = rp('Fork', 'Jam', 'Zebra')
KA = '\uE29C'   # huruf m Niawesang, ikon merek
LANG = 'tnt'
AKSEN, AKSEN_GELAP = '#2f6b55', '#8ccfb2'

# ---------------- Kepala dokumen ----------------
DESK = 'Ubah tulisan Latin ke aksara Malesung (Minahasa) secara langsung, dengan tiga sistem: Niawesang, Ruangapulu, dan suku kata Abadaga. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
DESK_LAMA = 'Ubah tulisan Latin ke aksara Jawa (hanacaraka) secara langsung, lengkap dengan pasangan, sandhangan, dan uraian tiap suku kata. Bisa sebaliknya, dan bisa dijadikan gambar. Gratis.'
s = s.replace(DESK_LAMA, DESK)
s = s.replace('Alih aksara Jawa · © 2026', 'Alih aksara Malesung · © 2026')
rep('<title>Alih Aksara Jawa Online: Latin ke Aksara Jawa (Hanacaraka) dan Sebaliknya</title>',
    '<title>Alih Aksara Malesung Online: Latin ke Aksara Malesung (Minahasa) dan Sebaliknya</title>')
s = s.replace('Alih Aksara Jawa: Latin ⇄ aksara Jawa dengan pasangan', 'Alih Aksara Malesung: Latin ⇄ aksara Malesung (Minahasa)')
s = s.replace('https://aksara.terus.in/jawa', 'https://aksara.terus.in/malesung')
s = s.replace("'aksara.terus.in/jawa'", "'aksara.terus.in/malesung'")
s = s.replace('aksara-jawa.png', 'aksara-malesung.png')
rep('content="#efe5d6" media', 'content="#e8ebe4" media')
rep('content="#1e1712" media', 'content="#0f1311" media')
rep('content="Alih aksara Jawa: tulisan ꦲꦏ꧀ꦱꦫ ꦗꦮ dan gambar keris"', 'content="Alih aksara Malesung: tulisan aksara Malesung pada batu Watu Pinawetengan"')
rep('<link rel="preload" href="fonts/NotoSansJavanese-Regular.woff2"', '<link rel="preload" href="fonts/Pinawetengan-Regular.woff2"')
potong('<meta name="claude:search" content="', '">',
       '<meta name="claude:search" content="Alat alih aksara Latin ke aksara Malesung, aksara Minahasa dari Sulawesi Utara, dan sebaliknya. Ada tiga sistem dari pedoman Aksara Malesung: Niawesang (alfabet 26 huruf), Ruangapulu (alfabet 20 huruf), dan Abadaga (76 huruf suku kata yang diperkenalkan kembali oleh H. M. Taulu). Aksara Malesung belum ada di Unicode, jadi ditulis di Area Penggunaan Pribadi dan ditampilkan dengan font Pinawetengan buatan sendiri. Ada uraian tiap huruf, editor gambar, serta kata-kata budaya Minahasa. Tampilannya berwarna hijau hutan Minahasa, dengan batu Watu Pinawetengan bertulis aksara Malesung yang bergoyang mengikuti tetikus.">')
potong("@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Regular.woff2')", "U+A980-A9DF}\n@font-face{font-family:'Aksara Jawa';src:url('fonts/NotoSansJavanese-Bold.woff2') format('woff2');font-weight:551 700;font-display:swap;unicode-range:U+20,U+A0,U+200C,U+200D,U+25CC,U+A980-A9DF}",
       "@font-face{font-family:'Aksara Malesung';src:url('fonts/Pinawetengan-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;size-adjust:145%;unicode-range:U+E240-E2AF}")
s = s.replace("'Aksara Jawa','Noto Sans Javanese'", "'Aksara Malesung'")
s = s.replace('"Aksara Jawa"', '"Aksara Malesung"')

# Palet: hijau hutan Minahasa, abu batu andesit, dan cokelat tanah
potong(' --hero:light-dark(#efe5d6,#1e1712);', ' --aks:light-dark(#3a2717,#f5ede3);',
       ' --hero:light-dark(#e8ebe4,#0f1311);--g1:light-dark(#9bb7a5,#2f4a3b);--g2:light-dark(#b4c9ba,#263d31);--g3:light-dark(#cbdacf,#1d3026);--g4:light-dark(#dfe7e0,#16241c);\n'
       f' --aksen:light-dark({AKSEN},{AKSEN_GELAP});\n'
       ' --lempeng-garis:light-dark(#5e625b,#7d8279);--lempeng-isi:light-dark(#8c9088,#4a4e48);--kilau:light-dark(#ffffff,#eef3ea);--bulan:light-dark(#f4f6f1,#18201b);--aksen-ink:light-dark(#ffffff,#08140f);\n'
       ' --kayu:light-dark(#6f5b3e,#8c7552);--kain-tinta:light-dark(#2b2e2a,#e2e8e0);\n'
       ' --bg:light-dark(#f5f7f3,#0c0f0d);--card:light-dark(#ffffff,#151a17);--ink:light-dark(#1b201c,#e8eee9);\n'
       ' --soft:light-dark(#5b645d,#a7b2aa);--line:light-dark(#dfe5df,#2a332d);--hover:light-dark(#edf2ed,#1c241f);\n'
       ' --aks:light-dark(#1b201c,#eef3ef);')
for a, b in [('#3a2717', '#1b201c'), ('%233a2717', '%231b201c'), ('#8b5a2b', AKSEN), ('#e0b787', AKSEN_GELAP),
             ('#6e4520', '#2b2e2a'), ('#f8f1e6', '#f1f5f0')]:
    s = s.replace(a, b)
rep("soga: ['#ecd7b8', '#cfa676']", "batu: ['#dfe2dc', '#a9aea6']")
rep("sogan: ['#5a3518', '#26140a']", "hutan: ['#1f3a2e', '#0b1611']")
s = s.replace(f"['{AKSEN}', 'soga']", f"['{AKSEN}', 'hijau hutan']").replace("['#1b201c', 'cokelat sogan']", "['#1b201c', 'hitam batu']")

# ---------------- Hero: batu Watu Pinawetengan bertulis aksara Malesung ----------------
BILAH = re.search(r'<path id="bilah" d="([^"]+)"', s).group(1)
s = s.replace('.keris-svg', '.lempeng-svg').replace('--keris-garis', '--lempeng-garis').replace('--keris-isi', '--lempeng-isi')
rep('#keris{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 570px}',
    '#lempeng{pointer-events:auto;cursor:pointer;transform-box:view-box;transform-origin:262px 640px}\n'
    '.lempeng-svg text{font-family:\'Aksara Malesung\',sans-serif;fill:var(--kain-tinta)}')
rep('.lempeng-svg{right:max(4vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:48vw}',
    '.lempeng-svg{right:max(3vw,8px);top:clamp(90px,10vw,120px);height:calc(100% - clamp(210px,20vw,240px));width:auto;max-width:50vw}')
rep('  .lempeng-svg{display:block;opacity:1;top:54px;right:-4px;height:196px;width:auto;max-width:none}',
    '  .lempeng-svg{display:block;opacity:1;top:52px;right:-18px;height:200px;width:auto;max-width:none}')

# Tulisan pada batu, dari atas ke bawah. Ukuran huruf dihitung dari lebar glif agar pas di dalam batu.
TEKS_BATU = ['I yayat u santi', 'Sitou timou', 'tumou tou', 'Mahesa Muhammad Elba', 'Allah subhanahu wa taala']
BARIS = ml(*TEKS_BATU)
BATU_Y = [262, 330, 398, 466, 534]
BATU_L = [200, 250, 250, 262, 228]       # lebar tempat tulisan tiap baris (batu membulat)
BATU = 'M118,452 C104,330 150,196 262,168 C372,140 424,250 414,372 C406,478 418,586 330,624 C246,660 140,640 122,560 C116,524 122,486 118,452 Z'
tulisan = ''.join(
    f'<text x="266" y="{y + 9}" text-anchor="middle" font-size="{min(42, BATU_L[k] * 100 / 145 / lebar_em(BARIS[k])):.1f}">{BARIS[k]}</text>'
    for k, y in enumerate(BATU_Y))
retak = ('<path d="M196,200 L214,236 L206,262 M360,190 L348,224 M396,450 L376,470 L380,500 M150,560 L176,574" '
         'fill="none" stroke="var(--lempeng-garis)" stroke-width="2" stroke-linecap="round" opacity=".7"/>')
lumut = ''.join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="var(--g1)" opacity=".75"/>'
                for x, y, rx, ry in [(150, 604, 30, 9), (210, 632, 26, 7), (378, 606, 22, 8), (300, 176, 18, 6)])
rumput = ''.join(f'<path d="M{x},654 q{d},-{t / 2} {d * 2},-{t}" fill="none" stroke="var(--g1)" stroke-width="2.4" stroke-linecap="round"/>'
                 for x, d, t in [(100, 4, 30), (112, -3, 24), (128, 5, 34), (392, -4, 28), (404, 3, 34), (420, -5, 24), (250, 3, 20), (270, -3, 18)])
PUSTAKA = f'''  <svg class="lempeng-svg" viewBox="0 0 520 780" aria-hidden="true">
    <defs>
      <linearGradient id="kilau" gradientUnits="userSpaceOnUse" x1="0" y1="0" x2="140" y2="70" gradientTransform="translate(230 80)">
        <stop offset="0" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".42" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset=".5" style="stop-color:var(--kilau)" stop-opacity=".35"/>
        <stop offset=".58" style="stop-color:var(--kilau)" stop-opacity="0"/>
        <stop offset="1" style="stop-color:var(--kilau)" stop-opacity="0"/>
      </linearGradient>
      <radialGradient id="batu-isi" cx=".38" cy=".3" r=".8">
        <stop offset="0" style="stop-color:var(--bulan)" stop-opacity=".55"/>
        <stop offset="1" style="stop-color:var(--bulan)" stop-opacity="0"/>
      </radialGradient>
      <clipPath id="atap-klip"><path d="{BATU}"/></clipPath>
      <!-- Bilah keris, dipakai pola di editor gambar -->
      <path id="bilah" d="{BILAH}"/>
    </defs>
    <g class="lapis" data-d=".25"><circle cx="262" cy="380" r="236" fill="var(--bulan)"/></g>
    <g class="lapis" data-d=".6" fill="none" stroke="var(--g1)" stroke-width="1.5" stroke-linecap="round" opacity=".8">
      <!-- Danau Tondano dan bukit di kejauhan -->
      <path d="M-40,700 C40,690 90,712 160,700 S280,688 340,700 S460,712 560,700"/>
      <path d="M20,730 C90,722 140,740 210,730 S330,720 400,730 S500,740 580,730"/>
      <path d="M-40,180 C40,166 90,192 160,180 S280,166 340,180"/>
    </g>
    <g class="lapis" data-d="1">
      <!-- Watu Pinawetengan, batu tempat leluhur Minahasa dipercaya berkumpul membagi wilayah. Tulisannya dalam aksara
           Malesung (Niawesang): seruan "I yayat u santi", semboyan "Sitou timou tumou tou",
           nama pembuat "Mahesa Muhammad Elba", dan nama Allah Subhanahu wa Ta'ala. -->
      <g id="lempeng" role="presentation">
        <ellipse cx="266" cy="648" rx="190" ry="16" fill="var(--g2)" opacity=".8"/>
        <path d="{BATU}" fill="var(--lempeng-isi)" stroke="var(--lempeng-garis)" stroke-width="2.5"/>
        <path d="{BATU}" fill="url(#batu-isi)"/>
        {retak}{lumut}
        <g clip-path="url(#atap-klip)">{tulisan}
          <rect x="90" y="130" width="350" height="530" fill="url(#kilau)" opacity=".9"/>
        </g>
        {rumput}
      </g>
    </g>
  </svg>
'''
potong('  <svg class="keris-svg" viewBox="0 0 520 820" aria-hidden="true">', '  <svg class="gunung"', PUSTAKA + '  <svg class="gunung"')

# Interaksi hero
rep("  // Hero: keris memiring dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)",
    "  // Hero: batu bergoyang dan berkilau mengikuti tetikus, kabut dan bulan bergeser (paralaks)")
rep("  const keris = document.getElementById('keris');", "  const keris = document.getElementById('lempeng');")
rep("  // Klik keris: kilau menyapu bilah dari pangkal ke ujung", "  // Klik batu: kilau menyapu dari atas ke bawah")
rep("keris.style.transform = `rotate(${(cx * 6).toFixed(2)}deg)`;", "keris.style.transform = `rotate(${(cx * 2).toFixed(2)}deg)`;")
rep("sapu = (1 - (1 - p) ** 3) * 460;", "sapu = -40 + (1 - (1 - p) ** 3) * 640;")
rep("    l.value = 'Aksara Jawa';", "    l.value = 'Aksara Malesung';")

# Nav dan judul
rep('<li class="basa"><a href="../sunda/" title="Alih aksara Sunda">Aksara Sunda</a></li>',
    '<li class="basa"><a href="../lontara/" title="Alih aksara Lontara">Aksara Lontara</a></li>')
rep('<a class="merek" href="#alat"><span class="aks" aria-hidden="true">ꦗ</span>Alih aksara Jawa</a>',
    f'<a class="merek" href="#alat"><span class="aks" aria-hidden="true">{KA}</span>Alih aksara Malesung</a>')
rep('<li class="teks"><a href="#paribasan">Paribasan</a></li>', '<li class="teks"><a href="#kata-minahasa">Kata Minahasa</a></li>')
rep('<p class="salam"><span class="aks" lang="jv-Java">ꦱꦸꦒꦼꦁ ꦫꦮꦸꦃ</span> Sugeng rawuh</p>',
    f'<p class="salam"><span class="aks" lang="{LANG}">{SALAM}</span> Tabea</p>')
rep('<h1>Alih aksara <i>Jawa</i></h1>', '<h1>Alih aksara <i>Malesung</i></h1>')
rep('<a href="#paribasan">Paribasan</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../sunda/">Aksara Sunda</a>',
    '<a href="#kata-minahasa">Kata Minahasa</a><a href="#huruf">Huruf</a><a href="#tanya">Tanya jawab</a><a class="ganti-basa" href="../lontara/">Aksara Lontara</a>')
rep('<p class="lead">Ketik dalam huruf Latin, aksara Jawa langsung muncul, lengkap dengan pasangan dan sandhangan. Bisa juga sebaliknya, dari aksara ke Latin.</p>',
    '<p class="lead">Aksara Malesung dari tanah Minahasa, Sulawesi Utara. Ketik dalam huruf Latin, lalu pilih sistemnya: Niawesang, Ruangapulu, atau suku kata Abadaga. <a href="#belum-unicode">Belum ada di Unicode</a>, jadi tulisannya hanya tampil dengan font Pinawetengan buatan situs ini.</p>')
seg = json.loads(subprocess.check_output(['node', '-e', 'const K=require(%s);console.log(JSON.stringify(K.analisis("Aksara Malesung",{sistem:"niawesang"}).map(s=>[s.a,s.l])))' % json.dumps(MESIN)]))
spans = ''.join(f'<span data-l="{l}">{a}</span>' if l.strip() else ' ' for a, l in seg)
potong('<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Jawa di kotak Latin">', '</button>',
       f'<button type="button" class="hero-aks aks" id="hero-aks" aria-label="Tulis Aksara Malesung di kotak Latin">{spans}</button>')

# ---------------- Alat ----------------
potong('<button type="button" id="tik-swara-hp"', '</button>', '')
potong('        <button type="button" id="tik-swara"', '</button>\n', '')
rep('''<textarea id="latin" spellcheck="false" autocomplete="off">Sugeng rawuh ing tanah Jawa.
Alon-alon waton kelakon.</textarea>''',
    '''<textarea id="latin" spellcheck="false" autocomplete="off">Sitou timou tumou tou.
Tabea Minahasa.</textarea>''')
rep('<button type="button" id="pb-acak" class="hanya-maju">Paribasan acak</button>', '<button type="button" id="pb-acak" class="hanya-maju">Kata acak</button>')
potong('      <p class="cat hanya-balik">Tempel tulisan aksara Jawa di sini.', '</p>\n      <p class="cat hanya-maju">',
       '      <p class="cat hanya-balik">Tempel tulisan aksara Malesung yang disalin dari situs ini, dari sistem mana pun. Awal kalimat otomatis diberi huruf kapital. Huruf n yang diikuti g diberi tanda petik, misalnya <b>pan\'gan</b>, agar tidak terbaca ng.</p>\n      <p class="cat hanya-maju">')
potong('<p class="cat hanya-maju">e = pepet', '</p>',
       f'<p class="cat hanya-maju" id="cat-sistem"><b>Niawesang</b> adalah alfabet 26 huruf seperti huruf Latin, ditambah huruf <b>ng</b>: <b>Malesung</b> → <span class="aks">{C_MALESUNG}</span>. '
       f'<b>Ruangapulu</b> hanya punya 20 huruf, jadi f dan v ditulis p, j ditulis dc, q ditulis k, x ditulis ks, dan z ditulis s. '
       f'<b>Abadaga</b> menulis per suku kata: <b>Malesung</b> → <span class="aks">{A_MALESUNG}</span> (ma·le·su·ng); konsonan mati ditulis dengan suku kata -e bergaris bawah. '
       f'Ketik <b>^</b> atau tanda petik untuk memisahkan, misalnya <b>pan\'gan</b>. Angka dan tanda baca tetap.</p>')
rep('<span id="lbl-kanan">Aksara Jawa</span> <span class="aks hanya-maju" aria-hidden="true">ꦲꦏ꧀ꦱꦫ ꦗꦮ</span>',
    f'<span id="lbl-kanan">Aksara Malesung</span> <span class="aks hanya-maju" aria-hidden="true">{JUDUL}</span>')
rep('<div class="seg hanya-maju" role="group" aria-label="Spasi antarkata">', '<div class="seg hanya-maju" role="group" aria-label="Spasi antarkata" style="display:none">')
SISTEM_SEG = ('<div class="seg hanya-maju" role="group" aria-label="Sistem aksara Malesung" id="sistem">'
              '<button type="button" data-sistem="niawesang" aria-pressed="true" title="Alfabet 26 huruf, huruf F J Q V W X Z dibentuk dari huruf asal yang diberi titik atau garis">Niawesang</button>'
              '<button type="button" data-sistem="ruangapulu" aria-pressed="false" title="Alfabet 20 huruf: f, v → p; j → dc; q → k; x → ks; z → s">Ruangapulu</button>'
              '<button type="button" data-sistem="abadaga" aria-pressed="false" title="Suku kata: 5 vokal, 70 suku kata, dan ng">Abadaga</button></div>')
rep('Berspasi</button>\n        </div></div>\n      <div id="hasil"', 'Berspasi</button>\n        </div>' + SISTEM_SEG + '</div>\n      <div id="hasil"')
rep('<div class="seg" role="group" aria-label="Spasi antarkata" id="g-spasi-baris">', '<div class="seg" role="group" aria-label="Spasi antarkata" id="g-spasi-baris" style="display:none">')
rep('<div id="hasil" class="aks" lang="jv-Java" aria-live="polite"></div>', f'<div id="hasil" class="aks" lang="{LANG}" aria-live="polite"></div>')
rep('<p><b>Mau menulis aksara Jawa di aplikasi lain?</b> Pasang font aksara Jawa, misalnya Noto Sans Javanese, agar pasangannya tampil seperti di sini. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Font Noto</a>',
    '<p><b>Mau menulis aksara Malesung di aplikasi lain?</b> Aksara Malesung belum ada di Unicode, jadi teks yang disalin hanya tampil bila font Pinawetengan terpasang; tanpa font itu tampil kotak-kotak. Untuk WhatsApp atau Instagram, jadikan gambar saja.</p>\n        <a class="sekunder" href="fonts/Pinawetengan-Regular.ttf" download>Unduh font Pinawetengan</a>')
rep("#tik-swara .aks{font-size:18px;line-height:1;margin-left:2px;color:var(--aksen)}\n", '')
rep(".swara-cepat{font-family:'Aksara Malesung',sans-serif!important}\n", '')
rep('  #tik-e,#tik-swara,#hapus{display:none}\n  .swara-cepat{min-width:44px;padding:0 8px;font-size:18px}\n', '  #hapus{display:none}\n')
s = s.replace('Sorot atau sentuh suku kata untuk melihat cara membacanya.', 'Sorot atau sentuh huruf untuk melihat cara membacanya.')

# Skrip alat
rep("  const { alihAksara, analisis, balik, NGLEGENA } = window.AksaraJawa;",
    "  const { alihAksara, analisis, balik, AB, NW, MATI, VOKAL, KONSONAN, ABJAD, TURUNAN, SERAPAN } = window.AksaraMalesung;")
s = s.replace("'aksj-'", "'aksml-'")
rep("encodeURIComponent('Alih aksara Jawa')", "encodeURIComponent('Alih aksara Malesung')")
rep("$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Jawa';", "$('lbl-kiri').textContent = a === 'maju' ? 'Tulisan Latin' : 'Aksara Malesung';")
rep("$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Jawa' : 'Tulisan Latin';", "$('lbl-kanan').textContent = a === 'maju' ? 'Aksara Malesung' : 'Tulisan Latin';")
rep("    hasil.lang = a === 'maju' ? 'jv-Java' : 'jv';\n    latin.lang = a === 'maju' ? 'jv' : 'jv-Java';",
    "    hasil.lang = a === 'maju' ? 'tnt' : 'tnt-Latn';\n    latin.lang = a === 'maju' ? 'tnt-Latn' : 'tnt';")
rep("  const CONTOH = ['Sugeng énjing', 'Yogyakarta', 'Surakarta', 'Semarang', 'sastra', 'kraton', 'Indonésia', 'Ajining dhiri dumunung ana ing lathi'];",
    "  const CONTOH = ['Tomohon', 'Tondano', 'Manado', 'Minahasa', 'Bitung', 'Kawangkoan', 'Tompaso', 'Langowan', 'Sonder', 'Kolintang', 'Mapalus'];")
rep("  setSpasi(ambil('spasi') === 'ya');", "  setSpasi(true);")

# Tombol é tidak perlu: e dan é ditulis sama dalam aksara Malesung
rep('<button type="button" id="tik-e" class="hanya-maju">Sisipkan é</button>', '<button type="button" id="tik-e" class="hanya-maju" hidden>Sisipkan é</button>')
rep('<button type="button" id="tik-e-hp" class="e-cepat hanya-maju" aria-label="Sisipkan é">é</button>', '<button type="button" id="tik-e-hp" class="e-cepat hanya-maju" aria-label="Sisipkan é" hidden>é</button>')

HURUF_JS = r'''  const tile = (aks, lat, nama, sisipan = lat) =>
    `<button type="button" class="tile" data-s="${sisipan}"><span class="aks">${aks}</span><b>${lat}</b>${nama ? `<small>${nama}</small>` : ''}</button>`;
  $('g-wyanjana').innerHTML = ABJAD.map(l => tile(NW[l], l, TURUNAN[l] ? `dari ${TURUNAN[l]}` : '')).join('') + tile(NW.ng, 'ng', '');
  $('g-ngimbang').innerHTML = Object.entries(SERAPAN).map(([l, g]) =>
    tile([...g].map(h => NW[h]).join(''), l, `ditulis ${l === 'w' ? 'b' : g}`, l)).join('');
  $('g-sandhangan').innerHTML = VOKAL.map(v => tile(AB[v], v, 'vokal')).join('')
    + KONSONAN.map(k => VOKAL.map(v => tile(AB[k + v], k + v, '')).join('')).join('')
    + tile(AB.ng, 'ng', '') + tile(AB.ne + MATI, 'n', 'mati: ne + garis bawah', 'n ');
  document.querySelector('.ref').addEventListener('click', e => {
    const b = e.target.closest('.tile'); if (!b || !b.dataset.s) return;
    sisip(b.dataset.s);
  });
'''
potong("  const SANDHANGAN = [['ꦏꦶ', 'ki', 'wulu']", "    sisip((b.closest('#g-swara, #g-murda') ? '^' : '') + b.dataset.s);\n  });\n", HURUF_JS)
rep("$('status').textContent = arah === 'maju' ? 'Tersalin. Pasang font aksara Jawa agar pasangan tampil, atau pakai Buat gambar.' : 'Tersalin';",
    "$('status').textContent = arah === 'maju' ? 'Tersalin. Teks tampil sebagai aksara Malesung hanya bila font Pinawetengan terpasang, atau pakai Buat gambar.' : 'Tersalin';")
potong("  // Aksara gedhé:", "  // Tombol é di atas kotak", "  // Tombol é di atas kotak")

# ---------------- Kata-kata Minahasa (pengganti paribasan) ----------------
KATA_DATA = [
    {'l': 'Sitou timou tumou tou',
     'a': 'Semboyan dari Dr. G. S. S. J. Ratulangi, pahlawan nasional dari Minahasa: manusia hidup untuk menghidupkan, atau memanusiakan, manusia lain.',
     's': 'Semboyan'},
    {'l': 'Watu Pinawetengan', 'a': 'Batu besar di Tompaso, Minahasa, tempat para leluhur Minahasa dipercaya berkumpul untuk membagi wilayah dan bersepakat. Permukaannya bergores gambar dan garis yang belum terbaca. Font aksara Malesung di situs ini dinamai dari batu ini.',
     's': 'Situs budaya'},
    {'l': 'Waruga', 'a': 'Kubur batu leluhur Minahasa berupa peti batu dengan tutup seperti atap rumah. Jenazah diletakkan dalam posisi duduk. Kumpulan waruga yang terkenal ada di Sawangan, Minahasa Utara.',
     's': 'Kubur batu'},
    {'l': 'Kabasaran', 'a': 'Tari perang Minahasa. Penarinya berpakaian merah, membawa pedang atau tombak, dan menari dengan wajah garang diiringi tambur dan gong.',
     's': 'Tari'},
    {'l': 'Kolintang', 'a': 'Alat musik pukul dari bilah-bilah kayu yang disusun di atas peti kayu, dimainkan bersama dalam satu kelompok. Kolintang berasal dari Minahasa.',
     's': 'Musik'},
    {'l': 'Mapalus', 'a': 'Tradisi gotong royong Minahasa: warga bergantian saling membantu mengolah kebun, membangun rumah, atau menyiapkan hajatan keluarga.',
     's': 'Tradisi'},
]
for k in KATA_DATA:
    k['x'] = ml(k['l'])[0]
kartu = '\n'.join(
    f'''    <figure class="kutip" data-i="{i}">
      <blockquote><p class="aks" lang="{LANG}">{html.escape(k['x'])}</p><p class="l" lang="tnt-Latn">{html.escape(k['l'])}</p></blockquote>
      <p class="arti">{html.escape(k['a'])}</p>
      <figcaption>{html.escape(k['s'])}</figcaption>
      <div class="row"><button type="button" data-aksi="tulis">Tulis di alat</button><button type="button" data-aksi="gambar">Jadikan gambar</button></div>
    </figure>''' for i, k in enumerate(KATA_DATA))
KATA_HTML = f'''<section class="kt" id="kata-minahasa"><div class="wrap">
  <div class="pb-kepala">
    <p class="kicker"><span class="aks" aria-hidden="true">{KATA_A}</span> Tanah Malesung</p>
    <h2>Kata-kata Minahasa</h2>
    <p class="isi">Semboyan, batu, tari, musik, dan tradisi dari tanah Minahasa, ditulis dalam aksara Malesung. Klik <b>Tulis di alat</b> untuk melihat uraian tiap hurufnya.</p>
  </div>
  <div class="kutip-daftar">
{kartu}
  </div>
</div></section>'''
potong('<section class="pb" id="paribasan"><div class="wrap">', '</div></section>', KATA_HTML)

KATA_CSS = '''
/* Kata-kata Minahasa */
.kt{padding:clamp(56px,8vw,96px) 0 clamp(24px,4vw,40px)}
.kutip-daftar{columns:3 300px;column-gap:16px;margin-top:28px}
.kutip{margin:0 0 16px;break-inside:avoid;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px 22px 18px;display:flex;flex-direction:column;gap:10px}
.kutip blockquote{margin:0}
.kutip .aks{font-size:30px;line-height:1.6;color:var(--aks);margin:0;overflow-wrap:anywhere}
.kutip .l{font:italic 400 19px/1.45 var(--serif);color:var(--ink);margin:6px 0 0}
.kutip .arti{margin:0;color:var(--soft);font-size:15px}
.kutip figcaption{font-size:13px;color:var(--aksen);font-weight:600}
.kutip .row{margin-top:auto;padding-top:6px}
/* Pilihan sistem dan tabel Abadaga */
#sistem button{padding-inline:11px}
#tik-e,#tik-e-hp{display:none!important}
#g-sandhangan{grid-template-columns:repeat(5,minmax(0,1fr));max-width:600px}
'''
rep('/* Arah & uraian */', KATA_CSS + '\n/* Arah & uraian */')

KATA_JS = '''<script>
{
  // Kata-kata Minahasa: tulis ke alat atau jadikan gambar
  const $ = id => document.getElementById(id);
  const DATA = %s;
  const isi = t => { const l = $('latin'); if ($('arah-balik').getAttribute('aria-pressed') === 'true') $('arah-maju').click(); l.value = t; l.dispatchEvent(new Event('input', { bubbles: true })); };
  document.querySelector('.kutip-daftar').addEventListener('click', e => {
    const b = e.target.closest('button[data-aksi]'); if (!b) return;
    const t = DATA[b.closest('.kutip').dataset.i];
    if (b.dataset.aksi === 'tulis') { isi(t); $('alat').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
    else { window.editorAksara?.muat(t, { pasangan: true, spasi: true }); $('gambar').scrollIntoView({ behavior: 'smooth', block: 'start' }); }
  });
  // Tombol "Kata acak" di alat alih aksara
  $('pb-acak').addEventListener('click', () => isi(DATA[Math.floor(Math.random() * DATA.length)]));
}
{
  // Pilihan sistem: Niawesang, Ruangapulu, atau Abadaga. Disimpan di perangkat dan dipakai juga oleh editor gambar
  // dan halaman Dokumen.
  const M = window.AksaraMalesung, kotak = document.getElementById('sistem');
  const tandai = () => kotak.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', b.dataset.sistem === M.sistem));
  tandai();
  kotak.addEventListener('click', e => {
    const b = e.target.closest('button[data-sistem]'); if (!b || b.dataset.sistem === M.sistem) return;
    M.aturSistem(b.dataset.sistem); tandai();
    const l = document.getElementById('latin');
    if (document.getElementById('arah-balik').getAttribute('aria-pressed') !== 'true') l.dispatchEvent(new Event('input', { bubbles: true }));
    window.editorAksara?.segarkan();
    window.lacak?.('sistem_ganti', { sistem: M.sistem });
  });
}
</script>''' % json.dumps([k['l'] for k in KATA_DATA], ensure_ascii=False)
potong('<script>\n{\n  // Lorem ipsum paribasan Jawa', '</script>', KATA_JS)

# ---------------- Huruf ----------------
HURUF_HTML = f'''<section class="ref" id="huruf"><div class="wrap">
  <div class="judul">
    <h2>Huruf aksara Malesung</h2>
    <span class="aks" aria-hidden="true">{JUDUL}</span>
    <p class="cat">Klik huruf untuk menambahkannya ke kotak Latin.</p>
    <p class="cat">Bentuk huruf mengikuti pedoman <i>Aksara Malesung: Sebuah Pedoman Singkat</i> dan tabel H. M. Taulu (1980) yang digambar ulang Christopher Miller (2011), lalu digambar ulang dengan goresan sendiri. Kodenya di Area Penggunaan Pribadi Unicode, karena aksara Malesung belum ada di Unicode.</p>
  </div>
  <h3>Niawesang <span class="aks" aria-hidden="true">{NIA_A}</span><small>26 huruf dan ng; F J Q V W X Z dibentuk dari huruf asal yang diberi titik atau garis</small></h3>
  <div class="grid" id="g-wyanjana"></div>
  <h3>Ruangapulu <span class="aks" aria-hidden="true">{RUANG_A}</span><small>20 huruf: huruf Niawesang tanpa F J Q V X Z; W sama dengan B</small></h3>
  <div class="grid" id="g-ngimbang"></div>
  <h3>Abadaga <span class="aks" aria-hidden="true">{ABA_A}</span><small>76 huruf suku kata: 5 vokal, 14 konsonan × 5 vokal, dan ng</small></h3>
  <div class="grid" id="g-sandhangan"></div>
</div></section>'''
potong('<section class="ref" id="huruf"><div class="wrap">', '</div></section>', HURUF_HTML)

# ---------------- Tanya jawab ----------------
A_ = lambda t: f'<span class="aks" lang="{LANG}">{t}</span>'
SUMBER_HTML = ('Sumber: <i>Aksara Malesung: Sebuah Pedoman Singkat</i> (PDF, penulis tidak disebut); '
               'Christopher Miller (2011), <a href="https://www.unicode.org/notes/tn35/">Unicode Technical Note #35</a>, bagian 4.4 dan Tabel 19, '
               'yang menggambar ulang tabel dalam H. M. Taulu (1980), <i>Sejarah terciptanya Watu Pinawetengan dan piagam-piagamnya</i>.')
FAQ = [
    ('Apa itu aksara Malesung?',
     'Aksara Malesung adalah aksara yang dikaitkan dengan orang Minahasa di ujung utara Pulau Sulawesi. Malesung adalah nama lama tanah Minahasa, yang kini meliputi Kabupaten Minahasa, Minahasa Utara, Minahasa Selatan, Minahasa Tenggara, serta Kota Manado, Bitung, dan Tomohon. Aksara ini dikenal kembali lewat buku sejarawan Minahasa Hersevien M. Taulu tahun 1980. Pedoman Aksara Malesung membaginya menjadi tiga sistem: Abadaga (suku kata), Ruangapulu (alfabet 20 huruf), dan Niawesang (alfabet 26 huruf).',
     'Aksara Malesung adalah aksara yang dikaitkan dengan orang Minahasa di ujung utara Pulau Sulawesi. <b>Malesung</b> adalah nama lama tanah Minahasa, yang kini meliputi Kabupaten Minahasa, Minahasa Utara, Minahasa Selatan, Minahasa Tenggara, serta Kota Manado, Bitung, dan Tomohon. Aksara ini dikenal kembali lewat buku sejarawan Minahasa <b>Hersevien M. Taulu</b> tahun 1980. Pedoman <i>Aksara Malesung</i> membaginya menjadi tiga sistem: <b>Abadaga</b> (suku kata), <b>Ruangapulu</b> (alfabet 20 huruf), dan <b>Niawesang</b> (alfabet 26 huruf).'),
    ('Kenapa teks yang disalin tampil kotak-kotak?',
     'Aksara Malesung belum ada di Unicode, standar huruf komputer. Hurufnya ditaruh di Area Penggunaan Pribadi (Private Use Area) U+E240–U+E2AF dan hanya tampil dengan font Pinawetengan buatan situs ini. Di perangkat lain teksnya tampil sebagai kotak. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan editor gambar. Fontnya bisa diunduh gratis dengan lisensi SIL Open Font License 1.1.',
     'Aksara Malesung belum ada di <b>Unicode</b>, standar huruf komputer. Hurufnya ditaruh di Area Penggunaan Pribadi (<i>Private Use Area</i>) U+E240–U+E2AF dan hanya tampil dengan font <b>Pinawetengan</b> buatan situs ini. Di perangkat lain teksnya tampil sebagai kotak. Untuk dibagikan ke WhatsApp atau Instagram, jadikan gambar dengan <a href="#gambar">editor gambar</a>. Fontnya bisa <a href="fonts/Pinawetengan-Regular.ttf" download>diunduh gratis</a> dengan lisensi SIL Open Font License 1.1.'),
    ('Apakah aksara Malesung aksara kuno?',
     'Belum bisa dipastikan. Sejauh yang diketahui, satu-satunya sumber tertulis aksara ini adalah buku H. M. Taulu (1980), yang memuat tabel huruf dan contoh piagam dalam bahasa Minahasa. Naskah aslinya belum ditemukan, dan goresan pada batu Watu Pinawetengan belum terbaca. Christopher Miller dalam laporannya untuk Unicode (2011) menyebut keaslian aksara ini belum jelas, tetapi bentuk hurufnya cukup mirip dengan tulisan tangan aksara Filipina kuno sehingga kemungkinan besar bukan rekaan semata. Situs ini menyajikan aksara Malesung seperti dalam pedomannya, tanpa mengambil sikap soal usianya.',
     'Belum bisa dipastikan. Sejauh yang diketahui, satu-satunya sumber tertulis aksara ini adalah buku H. M. Taulu (1980), yang memuat tabel huruf dan contoh piagam dalam bahasa Minahasa. Naskah aslinya belum ditemukan, dan goresan pada batu Watu Pinawetengan belum terbaca. Christopher Miller dalam <a href="https://www.unicode.org/notes/tn35/">laporannya untuk Unicode (2011)</a> menyebut keaslian aksara ini belum jelas, tetapi bentuk hurufnya cukup mirip dengan tulisan tangan aksara Filipina kuno sehingga kemungkinan besar bukan rekaan semata. Situs ini menyajikan aksara Malesung seperti dalam pedomannya, tanpa mengambil sikap soal usianya.'),
    ('Apa beda Niawesang, Ruangapulu, dan Abadaga?',
     'Abadaga adalah sistem suku kata dengan 76 huruf: 5 vokal, 14 baris konsonan yang masing-masing punya 5 bentuk untuk a, e, i, o, u, dan huruf ng. Ruangapulu (bahasa Tontemboan: dua puluh) menyederhanakannya menjadi alfabet 20 huruf, jadi f dan v ditulis p, j ditulis dc, q ditulis k, x ditulis ks, dan z ditulis s. Niawesang (bahasa Tontemboan: ditambahi) menambah huruf F J Q V W X Z dari huruf asal yang diberi titik atau garis, sehingga hurufnya 26 seperti huruf Latin. Situs ini memakai Niawesang sebagai bawaan; pilih sistem lain di atas kotak hasil.',
     f'<b>Abadaga</b> adalah sistem suku kata dengan 76 huruf: 5 vokal, 14 baris konsonan yang masing-masing punya 5 bentuk untuk a, e, i, o, u, dan huruf ng: <i>Minahasa</i> {A_(A_MINAHASA)}. <b>Ruangapulu</b> (bahasa Tontemboan: dua puluh) menyederhanakannya menjadi alfabet 20 huruf, jadi f dan v ditulis p, j ditulis dc, q ditulis k, x ditulis ks, dan z ditulis s: <i>Jam</i> {A_(R_JAM)}. <b>Niawesang</b> (bahasa Tontemboan: ditambahi) menambah huruf F J Q V W X Z dari huruf asal yang diberi titik atau garis, sehingga hurufnya 26 seperti huruf Latin: <i>Jam</i> {A_(C_JAM)}. Situs ini memakai Niawesang sebagai bawaan; pilih sistem lain di atas kotak hasil.'),
    ('Bagaimana cara mengubah tulisan Latin ke aksara Malesung?',
     'Ketik atau tempel tulisan Latin di kotak alih aksara. Aksara Malesung langsung muncul di sebelahnya. Pilih sistem Niawesang, Ruangapulu, atau Abadaga di atas kotak hasil; pilihan itu juga dipakai editor gambar dan halaman Dokumen. Sorot atau sentuh huruf untuk melihat uraiannya. Dalam Abadaga, konsonan mati ditulis dengan suku kata -e yang diberi garis bawah. Untuk arah sebaliknya, pilih Aksara → Latin.',
     f'Ketik atau tempel tulisan Latin di <a href="#alat">kotak alih aksara</a>. Aksara Malesung langsung muncul di sebelahnya. Pilih sistem <b>Niawesang</b>, <b>Ruangapulu</b>, atau <b>Abadaga</b> di atas kotak hasil; pilihan itu juga dipakai editor gambar dan halaman Dokumen. Sorot atau sentuh huruf untuk melihat uraiannya. Dalam Abadaga, konsonan mati ditulis dengan suku kata -e yang diberi garis bawah: <i>Manado</i> {A_(A_MATI)}. Untuk arah sebaliknya, pilih <b>Aksara → Latin</b>.'),
    ('Dari mana bentuk huruf di situs ini?',
     'Font Pinawetengan digambar oleh Mahesa Muhammad Elba dengan goresan sendiri, mengikuti tabel Abadaga, huruf Ruangapulu, dan huruf Niawesang dalam pedoman Aksara Malesung. Di pedoman itu beberapa suku kata Abadaga digambar sama persis, misalnya BA, BE, dan BO, sehingga tulisannya tidak bisa dibaca balik dengan pasti. Untuk suku kata itu, bentuknya dibedakan mengikuti tabel H. M. Taulu yang digambar ulang Christopher Miller (2011). HA dan HE dibedakan dengan titik, dan garis bawah tanda konsonan mati adalah tambahan font ini. Nama font diambil dari batu Watu Pinawetengan di Tompaso. Font ini berlisensi SIL Open Font License 1.1.',
     'Font <b>Pinawetengan</b> digambar oleh Mahesa Muhammad Elba dengan goresan sendiri, mengikuti tabel Abadaga, huruf Ruangapulu, dan huruf Niawesang dalam pedoman <i>Aksara Malesung</i>. Di pedoman itu beberapa suku kata Abadaga digambar sama persis, misalnya BA, BE, dan BO, sehingga tulisannya tidak bisa dibaca balik dengan pasti. Untuk suku kata itu, bentuknya dibedakan mengikuti tabel H. M. Taulu yang digambar ulang Christopher Miller (2011). HA dan HE dibedakan dengan titik, dan garis bawah tanda konsonan mati adalah tambahan font ini. Nama font diambil dari batu Watu Pinawetengan di Tompaso. Font ini berlisensi SIL Open Font License 1.1.<br><small>' + SUMBER_HTML + '</small>'),
    ('Apakah aksara Malesung punya angka dan tanda baca?',
     'Sumber yang kami temukan tidak memuat angka maupun tanda baca aksara Malesung. Di situs ini angka dan tanda baca Latin dibiarkan apa adanya.',
     'Sumber yang kami temukan tidak memuat angka maupun tanda baca aksara Malesung. Di situs ini angka dan tanda baca Latin dibiarkan apa adanya.'),
    ('Apakah alih aksara Malesung ini gratis dan aman?',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.',
     'Ya, gratis. Semua proses berjalan di browser, jadi teks yang diketik dan foto yang diunggah tidak dikirim ke server.'),
]
AKSARA_LAIN = [('sunda', 'Sunda'), ('jawa', 'Jawa'), ('kawi', 'Kawi'), ('bali', 'Bali'), ('batak', 'Batak'), ('rejang', 'Rejang'), ('lontara', 'Lontara'),
               ('burung', 'Burung'), ('jawi', 'Jawi'), ('minang', 'Minangkabau'), ('pallawa', 'Pallawa'), ('incung', 'Incung'), ('bima', 'Bima'),
               ('kanayatn', 'Kanayatn'), ('bilang', 'Bilang-bilang'), ('sumbawa', 'Sumbawa'), ('sunda-kuno', 'Sunda Kuno'), ('lota', 'Lota'),
               ('gayo', 'Gayo'), ('alifuru', 'Alifuru'), ('iban', 'Iban'), ('lampung', 'Lampung')]
FONT_LAIN = 'Sunda Pasangan, Tambo Alam, Yupa, Tanjung Tanah, Sangaji Kai, Adil Talino, Elong Maliung, Lawas, Pakuan, Kelimutu, Lut Tawar, Nunusaku, Batang Ai, Pesagi, dan Pinawetengan'
PEMBUAT_TANYA = 'Siapa yang membuat alih aksara Malesung ini?'
PEMBUAT_TEKS = ('Situs ini dibuat oleh Mahesa Muhammad Elba, yang juga membuat alih aksara ' + ', '.join(n for _, n in AKSARA_LAIN[:-1]) + ', dan ' + AKSARA_LAIN[-1][1] + ', '
                'serta font ' + FONT_LAIN + '.')

daftar = []
for i, (q, _, h) in enumerate(FAQ):
    idnya = ' id="belum-unicode"' if i == 1 else ''
    daftar.append(f'''    <details{idnya}{' open' if i in (0, 1, 2) else ''}>
      <summary><h3>{q}</h3></summary>
      <p>{h}</p>
    </details>''')
lama_pembuat = re.search(r'    <details>\n      <summary><h3>Siapa yang membuat alih aksara Jawa ini\?</h3></summary>.*?</details>', s, re.S).group(0)
baru_pembuat = lama_pembuat.replace('Siapa yang membuat alih aksara Jawa ini?', PEMBUAT_TANYA).replace(
    'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di',
    'yang juga membuat alih aksara ' + ', '.join(f'<a href="../{k}/">{n}</a>' for k, n in AKSARA_LAIN[:-1]) + f', dan <a href="../{AKSARA_LAIN[-1][0]}/">{AKSARA_LAIN[-1][1]}</a>, serta font')
assert baru_pembuat != lama_pembuat
TANYA_HTML = f'''<section class="tanya" id="tanya"><div class="wrap">
  <div class="judul">
    <h2>Tanya jawab seputar aksara Malesung</h2>
    <span class="aks" aria-hidden="true">{TANYA_A}</span>
  </div>
  <div class="daftar-tanya">
{chr(10).join(daftar)}
{baru_pembuat}
  </div>
</div></section>'''
potong('<section class="tanya" id="tanya"><div class="wrap">', '</div></section>', TANYA_HTML)
rep('</body>', '''<script>
{
  const buka = () => { if (location.hash === '#belum-unicode') document.getElementById('belum-unicode').open = true; };
  addEventListener('hashchange', buka); buka();
  document.addEventListener('click', e => { if (e.target.closest('a[href="#belum-unicode"]')) document.getElementById('belum-unicode').open = true; });
}
</script>
</body>''')

# JSON-LD
ld_awal = s.index('<script type="application/ld+json">') + len('<script type="application/ld+json">')
ld_akhir = s.index('</script>', ld_awal)
ld = json.loads(s[ld_awal:ld_akhir])
for node in ld['@graph']:
    if node['@type'] == 'Person':
        node['url'] = 'https://aksara.terus.in/malesung/'; node['image'] = 'https://aksara.terus.in/malesung/ikon/mahesa.jpg'
    if node['@type'] == 'WebApplication':
        node['@id'] = 'https://aksara.terus.in/malesung/#aplikasi'; node['name'] = 'Alih Aksara Malesung'
        node['url'] = 'https://aksara.terus.in/malesung/'; node['description'] = DESK; node['image'] = 'https://aksara.terus.in/malesung/og.png'
        node['featureList'] = ['Alih aksara Latin ke aksara Malesung (Minahasa)', 'Alih aksara Malesung ke Latin', 'Tiga sistem: Niawesang, Ruangapulu, dan Abadaga',
                               '76 huruf suku kata Abadaga', 'Uraian tiap huruf', 'Editor gambar aksara Malesung', 'Kata-kata budaya Minahasa', 'Font Pinawetengan']
    if node['@type'] == 'FAQPage':
        node['@id'] = 'https://aksara.terus.in/malesung/#tanya'
        node['mainEntity'] = [{'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': t}} for q, t, _ in FAQ] + [
            {'@type': 'Question', 'name': PEMBUAT_TANYA, 'acceptedAnswer': {'@type': 'Answer', 'text': PEMBUAT_TEKS}}]
s = s[:ld_awal] + '\n' + json.dumps(ld, ensure_ascii=False, indent=1) + '\n' + s[ld_akhir:]

# ---------------- Footer ----------------
rep('<div class="pamit aks" lang="jv-Java">ꦩꦠꦸꦂ ꦤꦸꦮꦸꦤ꧀<small>Matur nuwun</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>',
    f'<div class="pamit aks" lang="{LANG}">{TERIMA}<small>Terima kasih</small></div>\n    <p class="nuhun">kepada Allah dan semua pihak yang mendukung project ini.</p>')
rep('Aksara Jawa di halaman ini ditampilkan dengan font <a href="https://fonts.google.com/noto/specimen/Noto+Sans+Javanese">Noto Sans Javanese</a> (SIL Open Font License 1.1).\n    Ingin menulis aksara lain? Buka <a href="../sunda/">alih aksara Sunda</a>, <a href="../kawi/">alih aksara Kawi</a>, <a href="../bali/">alih aksara Bali</a>, <a href="../batak/">alih aksara Batak</a>, <a href="../rejang/">alih aksara Rejang</a>, <a href="../lontara/">alih aksara Lontara</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.',
    'Aksara Malesung di halaman ini ditampilkan dengan font <a href="fonts/Pinawetengan-Regular.ttf" download>Pinawetengan</a> (SIL Open Font License 1.1) di Area Penggunaan Pribadi Unicode.\n    Ingin menulis aksara lain? Buka alih aksara <a href="../lontara/">Lontara</a>, <a href="../alifuru/">Alifuru</a>, <a href="../bima/">Bima</a>, <a href="../lota/">Lota</a>, <a href="../sunda/">Sunda</a>, <a href="../jawa/">Jawa</a>, <a href="../bali/">Bali</a>, <a href="../batak/">Batak</a>, <a href="../gayo/">Gayo</a>, atau lihat semua aksara di <a href="../">aksara.terus.in</a>.')
rep('<small class="kredit">Font Noto Sans Javanese © The Noto Project Authors, SIL Open Font License 1.1.</small>',
    '<small class="kredit">Font Pinawetengan © 2026 Mahesa Muhammad Elba, SIL Open Font License 1.1.</small>')
s = s.replace('Tulis%20aksara%20Jawa%20lengkap%20dengan%20pasangannya', 'Tulis%20aksara%20Malesung%20(Minahasa)')
s = s.replace('aksara.terus.in%2Fjawa%2F', 'aksara.terus.in%2Fmalesung%2F')

# ---------------- Editor gambar ----------------
s = s.replace('AksaraJawa', 'AksaraMalesung')
rep('<p class="isi">Teks yang disalin ke WhatsApp atau Instagram biasanya kehilangan pasangannya.', '<p class="isi">Aksara Malesung belum ada di Unicode, jadi teks yang disalin ke WhatsApp atau Instagram tampil kotak-kotak. Agar tetap berbentuk aksara Malesung,')
rep('Agar tetap berbentuk aksara Malesung, Jadikan gambar saja:', 'Agar tetap berbentuk aksara Malesung, jadikan gambar:')
rep("garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: r.t.replace(/\\^/g, ''), font: huruf(r) })),",
    "garisSumber.forEach(runs => baris.push({ runs: runs.map(r => ({ t: AksaraMalesung.latinRapi(r.t), font: huruf(r) })),")
rep("src: 'Sugeng rawuh', jenis: 'aksara'", "src: 'Minahasa', jenis: 'aksara'")
rep("st.lapis.push(lapisBaru({ src: 'Sugeng rawuh',", "st.lapis.push(lapisBaru({ src: 'Tabea',")
rep("lapisBaru({ src: 'Alon-alon\\nwaton kelakon.', jenis: 'dua', ukuran: 96, ukuranLatin: 34, y: .46 })",
    "lapisBaru({ src: 'Sitou timou\\ntumou tou', jenis: 'dua', ukuran: 84, ukuranLatin: 32, y: .46 })")
rep("pasangan: true, spasi: false, manual: false", "pasangan: true, spasi: true, manual: false")
rep("  const HURUF_POLA = 'ꦲꦤꦕꦫꦏꦢꦠꦱꦮꦭꦥꦝꦗꦪꦚꦩꦒꦧꦛꦔ';", "  const HURUF_POLA = '" + ''.join('\\u%04X' % c for c in range(0xE290, 0xE2AB)) + "';")
s = s.replace("measureText('ꦗ')", f"measureText('{KA}')").replace("ctx.fillText('ꦗ',", f"ctx.fillText('{KA}',")
rep("const KETERANGAN = 'Ditulis dengan aksara Jawa di aksara.terus.in/jawa';", "const KETERANGAN = 'Ditulis dengan aksara Malesung di aksara.terus.in/malesung';")
rep("document.fonts.load('400 100px \"Aksara Malesung\"', 'ꦗꦮ'),", f"document.fonts.load('400 100px \"Aksara Malesung\"', '{KA}'),")
rep("document.fonts.load('700 100px \"Aksara Malesung\"', 'ꦗ'),", f"document.fonts.load('700 100px \"Aksara Malesung\"', '{KA}'),")
rep('<button type="button" id="g-tik-swara" class="aks" title="Aksara murda/swara untuk kata ini" aria-label="Tulis kata ini dengan aksara murda atau swara">ꦄ</button>', '')
potong("  $('g-tik-swara').addEventListener('click',", "\n", '')

# Sisa: judul, teks umum
s = s.replace('Alih aksara Jawa', 'Alih aksara Malesung').replace('alih aksara Jawa ini', 'alih aksara Malesung ini')
s = s.replace('* https://aksara.terus.in/jawa', '* https://aksara.terus.in/malesung')
s = s.replace('aksara Jawa', 'aksara Malesung').replace('Aksara Jawa', 'Aksara Malesung')
s = s.replace('aksara <a href="../jawa/">Malesung</a>', 'aksara <a href="../jawa/">Jawa</a>')
s = s.replace('lang="jv-Java"', f'lang="{LANG}"')

# Pemenggalan baris di editor: tanda mati tidak boleh terpisah dari hurufnya
rep('const LEKAT = /[\\uA9C0\\u{11F42}\\u{11F02}]/u;', 'const LEKAT = /\\uE28C/u;')
rep('&& !LEKAT.test(akhir)) kata.push(', '&& !LEKAT.test(g)) kata.push(')

rep('<span class="aks" aria-hidden="true">ꦒꦩ꧀ꦧꦂ</span> Bagikan ke media sosial', f'<span class="aks" aria-hidden="true">{GAMBAR_A}</span> Bagikan ke media sosial')
rep("'%cꦲꦏ꧀ꦱꦫ ꦗꦮ%c", f"'%c{JUDUL}%c")
rep('/* Paribasan */', '/* Kepala bagian kata Minahasa */')
sisa = re.findall('[ꦀ-꧟]+', s)
assert not sisa, ('masih ada aksara Jawa', sisa[:10])
import motif
rep('h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}',
    'h3 small{margin-left:auto;font:400 13px var(--sans);color:var(--soft)}\nh3 .aks{flex-shrink:0}\n@media (max-width:640px){h3:has(small){flex-wrap:wrap;row-gap:4px}h3 small{flex-basis:100%;margin-left:0}}')
s = motif.pasang(s, 'malesung', '#1b201c')
rep('.lead{', '.lead a{color:var(--aksen)}\n.lead{')
assert not re.search(r'AksaraGayo|LutTawar|aksara\.terus\.in/gayo|\bgay\b|E140-E15F', s), 'sisa Gayo'
# Kalimat pembuat diseragamkan: tidak mendaftar aksara satu per satu agar tidak usang setiap ada aksara baru
def _seragam_pembuat(s):
    import re as _re
    return _re.sub(r'yang juga membuat .*?\.(?=[\s"<])', lambda m: ('yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di <a href="/">aksara.terus.in</a>.' if '<' in m.group(0) else 'yang juga membuat alat alih aksara dan font untuk aksara Nusantara lain di aksara.terus.in.'), s)

s = _seragam_pembuat(s)
open(TUJUAN, 'w').write(s)
import versi
versi.pasang()
print('selesai', len(s))
