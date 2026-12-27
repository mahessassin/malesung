# Bangun ~/alih-aksara-malesung/dokumen/index.html dari halaman Dokumen Kawi
# Aksara Malesung ditulis di Area Penggunaan Pribadi U+E240–U+E2AF dan ditampilkan dengan font Pinawetengan
import os, re
SUMBER = os.path.join(os.path.dirname(__file__), '..', '..', 'alih-aksara-kawi', 'dokumen', 'index.html')
TUJUAN = os.path.join(os.path.dirname(__file__), '..', 'dokumen', 'index.html')
s = open(SUMBER, encoding='utf-8').read()
# Penanda versi dari halaman Kawi dibuang; versi.py memberi penanda baru untuk berkas repo ini
s = re.sub(r'((?:fonts/[\w.-]+\.woff2|transliterasi\.js|fitur\.js))\?v=[0-9a-f]+', r'\1', s)
# Buang bagian khusus Kawi (pilihan ejaan dan koreksi ketikan) yang ditandai KAWI-EJAAN
s = re.sub(r'[ \t]*<!-- KAWI-EJAAN -->.*?<!-- /KAWI-EJAAN -->\n|[ \t]*/\* KAWI-EJAAN \*/.*?/\* /KAWI-EJAAN \*/\n', '', s, flags=re.S)

def rep(a, b, n=1):
    global s
    c = s.count(a)
    assert c == n, (c, a[:90])
    s = s.replace(a, b)

def potong(awal, akhir, baru):
    global s
    a = s.index(awal); z = s.index(akhir, a)
    s = s[:a] + baru + s[z:]

# ---------- Kepala ----------
rep('<title>Dokumen Aksara Kawi: Tulis dalam Latin, Jadi Aksara Kawi, Sisipkan Gambar, lalu Cetak</title>',
    '<title>Dokumen Aksara Malesung: Tulis dalam Latin, Jadi Aksara Malesung, Sisipkan Gambar, lalu Cetak</title>')
rep('<meta name="description" content="Buat dokumen dalam aksara Kawi (aksara Jawa Kuno) langsung di browser. Ketik huruf Latin dengan ejaan ilmiah atau ketikan mudah, aksaranya muncul otomatis lengkap dengan pasangan dan layar. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">',
    '<meta name="description" content="Buat dokumen dalam aksara Malesung (Minahasa) langsung di browser. Ketik huruf Latin, aksaranya muncul otomatis dalam sistem Niawesang, Ruangapulu, atau suku kata Abadaga. Sisipkan gambar, cetak, atau simpan PDF. Gratis, dan dokumen hanya disimpan di perangkatmu.">')
rep('content="#ece4dc" media="(prefers-color-scheme: light)"', 'content="#e8ebe4" media="(prefers-color-scheme: light)"')
rep('content="#1b1513" media="(prefers-color-scheme: dark)"', 'content="#0f1311" media="(prefers-color-scheme: dark)"')
rep('<link rel="preload" href="../fonts/NotoSansKawi-VF.woff2" as="font" type="font/woff2" crossorigin>',
    '<link rel="preload" href="../fonts/Pinawetengan-Regular.woff2" as="font" type="font/woff2" crossorigin>')
rep("@font-face{font-family:'Aksara Kawi';src:url('../fonts/NotoSansKawi-VF.woff2') format('woff2');font-weight:100 900;font-display:swap;unicode-range:U+20,U+A0,U+200B-200D,U+25CC,U+11F00-11F5F}",
    "@font-face{font-family:'Aksara Malesung';src:url('../fonts/Pinawetengan-Regular.woff2') format('woff2');font-weight:400 700;font-display:swap;size-adjust:145%;unicode-range:U+E240-E2AF}")
# Palet hijau hutan Minahasa dari halaman alih aksara Malesung
for a, b in [('--hero:light-dark(#ece4dc,#1b1513);--g1:light-dark(#cfa48a,#7d5444);', '--hero:light-dark(#e8ebe4,#0f1311);--g1:light-dark(#9bb7a5,#2f4a3b);'),
             ('--aksen:light-dark(#a24e2a,#eaa27c);--aksen-ink:light-dark(#ffffff,#1d110c);', '--aksen:light-dark(#2f6b55,#8ccfb2);--aksen-ink:light-dark(#ffffff,#08140f);'),
             ('--bg:light-dark(#f8f3ef,#15100e);--card:light-dark(#fffcf9,#1e1714);--ink:light-dark(#33231b,#f1e6df);', '--bg:light-dark(#f5f7f3,#0c0f0d);--card:light-dark(#ffffff,#151a17);--ink:light-dark(#1b201c,#e8eee9);'),
             ('--soft:light-dark(#7a6458,#bba297);--line:light-dark(#ead9cf,#3b2c25);--hover:light-dark(#f5e9e1,#2b201b);', '--soft:light-dark(#5b645d,#a7b2aa);--line:light-dark(#dfe5df,#2a332d);--hover:light-dark(#edf2ed,#1c241f);'),
             ('--aks:light-dark(#33231b,#f6ece6);', '--aks:light-dark(#1b201c,#eef3ef);'),
             ('.hasil{overflow:auto;background:light-dark(#ebe3dc,#0d0907);', '.hasil{overflow:auto;background:light-dark(#e6ebe5,#070a08);')]:
    rep(a, b)
s = s.replace('#2a1d16', '#1b201c').replace('#c98a66', '#5fa587').replace('#d9bba8', '#b9d3c5').replace('#f6ede6', '#edf2ed').replace('#55443a', '#45524a')
# Glif Pinawetengan pendek: baris kertas bisa lebih rapat daripada Kawi
for a, b in [('.kertas p.aks-teks{font-size:var(--ukuran);line-height:2.25;', '.kertas p.aks-teks{font-size:var(--ukuran);line-height:2;'),
             ('.kertas .aks-daftar{font-size:var(--ukuran);line-height:2.25;', '.kertas .aks-daftar{font-size:var(--ukuran);line-height:2;')]:
    rep(a, b)

# ---------- Bilah dan alat tulis ----------
rep('<span class="aks" aria-hidden="true">𑼒</span><h1>Dokumen aksara Kawi</h1>', '<span class="aks" aria-hidden="true">\uE29C</span><h1>Dokumen aksara Malesung</h1>')
rep('title="Tulisan baku seperti di prasasti: kata disambung tanpa spasi"', 'title="Kata disambung tanpa spasi"')
rep('<div class="seg seg-mati" role="group" aria-label="Spasi antarkata">', '<div class="seg seg-mati" role="group" aria-label="Spasi antarkata" style="display:none">')
rep('title="Kata dipisah spasi agar mudah dibaca">Berspasi</button></div>',
    'title="Kata dipisah spasi agar mudah dibaca">Berspasi</button></div>'
    '<div class="seg seg-mati" role="group" aria-label="Sistem aksara Malesung" id="sistem">'
    '<button type="button" data-sistem="niawesang" title="Alfabet 26 huruf">Niawesang</button>'
    '<button type="button" data-sistem="ruangapulu" title="Alfabet 20 huruf: f, v → p; j → dc; q → k; x → ks; z → s">Ruangapulu</button>'
    '<button type="button" data-sistem="abadaga" title="Suku kata">Abadaga</button></div>')
potong('      <div class="papan" id="papan"', '      <p class="catat">',
       '      <div class="papan" id="papan" role="group" aria-label="Sisipkan tanda"><button type="button" data-h="^" title="Pemisah, misalnya n^g untuk n dan g" aria-label="Sisipkan pemisah">^</button>'
       + '</div>\n')
potong('      <p class="catat">', '</p>',
       '      <p class="catat">Pilih sistem di atas: <b>Niawesang</b> (26 huruf), <b>Ruangapulu</b> (20 huruf), atau suku kata <b>Abadaga</b>. <b>ng</b> punya huruf sendiri, ketik <b>n^g</b> untuk n dan g terpisah. Pilih kata lalu klik <b>B</b>, <i>I</i>, atau 🔗.')
rep('.papan button:hover{border-color:var(--aksen)}', '.papan button:hover{border-color:var(--aksen)}\n.papan button.tanda{font:500 13px var(--sans);padding:0 10px}')
rep('placeholder="Misalnya: Prasasti Canggal"', 'placeholder="Misalnya: Watu Pinawetengan"')

# ---------- Bantuan ----------
potong('    <h3>Menulis</h3>', '    <h3>Tebal, miring, ukuran, dan tautan</h3>', '''    <h3>Menulis</h3>
    <p>Ketik dalam huruf Latin di kolom <b>Tulis</b>. Hasilnya langsung tampil dalam aksara Malesung di kertas. Klik bagian mana pun di kertas untuk menyuntingnya.</p>
    <ul>
      <li>Pilih sistem di atas kolom tulis. Pilihan ini sama dengan pilihan di halaman alih aksara.</li>
      <li><b>Niawesang</b>: satu huruf Latin menjadi satu huruf Malesung, seperti alfabet: <i>Minahasa</i> → <span class="aks" data-aks="Minahasa" data-sistem="niawesang"></span>. <b>Ruangapulu</b> sama, tetapi f dan v ditulis p, j ditulis dc, q ditulis k, x ditulis ks, dan z ditulis s.</li>
      <li><b>Abadaga</b> menulis per suku kata: <i>Minahasa</i> → <span class="aks" data-aks="Minahasa" data-sistem="abadaga"></span>. Konsonan mati ditulis dengan suku kata -e bergaris bawah: <i>Manado</i> → <span class="aks" data-aks="Manado" data-sistem="abadaga"></span>.</li>
      <li><b>ng</b> punya huruf sendiri; ketik <b>n^g</b> untuk n dan g terpisah. Angka dan tanda baca tetap.</li>
    </ul>
''')
potong('    <h3>Menempel ke Word atau aplikasi lain</h3>', '  </div>\n</dialog>', '''    <h3>Menempel ke Word atau aplikasi lain</h3>
    <p><b>Dokumen → Salin teks aksara</b> menyalin teksnya dengan kode Area Penggunaan Pribadi, karena aksara Malesung belum ada di Unicode. Di Word, pasang font <a href="../fonts/Pinawetengan-Regular.ttf" download>Pinawetengan</a> agar tampil sebagai aksara Malesung; dengan font lain, teksnya tampil sebagai kotak. Untuk dikirim ke orang lain, PDF lebih aman.</p>
''')
rep('Nomornya otomatis ditulis dengan angka Kawi, misalnya <span class="aks" data-aks="1"></span>, <span class="aks" data-aks="2"></span>.',
    'Nomornya ditulis dengan angka biasa, misalnya 1, 2.')

# ---------- Skrip ----------
rep("  const { alihAksara, latinRapi } = window.AksaraKawi;", "  const { alihAksara, latinRapi } = window.AksaraMalesung;")
rep("""  // tanpa memisahkan pasangan (sesudah penyambung U+11F42) atau layar (U+11F02) dari konsonannya
  const putus = t => t.replace(/(?<=[^\\s\\u{11F42}\\u{11F02}\\p{Nd}])(?=[\\p{Lo}\\p{Nd}])/gu, '\\u200B');""",
    """  // di antara huruf Malesung (Area Penggunaan Pribadi), tetapi tidak sebelum tanda mati U+E28C
  const putus = t => t.replace(/(?<=[^\\s])(?=\\p{Co})(?!\\uE28C)/gu, '\\u200B');""")
rep("  const SETELAN = { spasi: false, ukuran: 18, rata: 'kiri', latin: false };", "  const SETELAN = { spasi: true, ukuran: 18, rata: 'kiri', latin: false };")
rep("  const aks = t => { const h = alihAksara(t, { pasangan: true, spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };",
    "  const aks = t => { const h = alihAksara(t, { spasi: !!dok.setelan.spasi }); return garis(dok.setelan.spasi ? h : putus(h)); };")
rep("""      { id: idBaru(), jenis: 'judul', teks: 'Swasti śrī' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Bhinnêka tunggal ika tan hana dharma mangrwa.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Kawi. Tulis dengan huruf Latin, aksaranya langsung muncul. Angka juga otomatis, misalnya tahun 1948 Śaka.' },""",
    """      { id: idBaru(), jenis: 'judul', teks: 'Tabea Minahasa' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Sitou timou tumou tou.' },
      { id: idBaru(), jenis: 'paragraf', teks: 'Ini contoh dokumen dalam aksara Malesung. Tulis dengan huruf Latin, aksaranya langsung muncul. Pilih sistem Niawesang, Ruangapulu, atau Abadaga di atas kolom tulis.' },""")
rep("pesan('Teks aksara disalin. Di Word, pakai font Noto Sans Kawi agar tampil benar.');", "pesan('Teks aksara disalin. Di Word, pakai font Pinawetengan agar tampil sebagai aksara Malesung.');")
rep("const A = window.AksaraKawi;", "const A = window.AksaraMalesung;")
rep("el.textContent = A.alihAksara(el.dataset.aks, { pasangan: true, spasi: false }); el.lang = 'kaw-Kawi';",
    "el.textContent = A.alihAksara(el.dataset.aks, { sistem: el.dataset.sistem }); el.lang = 'tnt';")

rep("    const A = x => alihAksara(x, { pasangan: true, spasi: !!dok.setelan.spasi });", "    const A = x => alihAksara(x, { spasi: !!dok.setelan.spasi });")
rep("\n  // ---------- Menu turun ----------", '''
  // Sistem aksara Malesung (Niawesang, Ruangapulu, Abadaga): pilihan bersama dengan halaman alih aksara
  {
    const M = window.AksaraMalesung, kotak = $('sistem');
    const tandai = () => kotak.querySelectorAll('button').forEach(b => b.setAttribute('aria-pressed', b.dataset.sistem === M.sistem));
    tandai();
    kotak.addEventListener('click', e => {
      const b = e.target.closest('button[data-sistem]'); if (!b || b.dataset.sistem === M.sistem) return;
      M.aturSistem(b.dataset.sistem); tandai();
      gambarKertas(); daftar.querySelectorAll('textarea').forEach(cuplik);
      lacak('dokumen_sistem', { sistem: M.sistem });
    });
  }

  // ---------- Menu turun ----------''')

# ---------- Penggantian umum ----------
s = s.replace("'Aksara Kawi','Noto Sans Kawi'", "'Aksara Malesung'")
s = s.replace(' (aksara Jawa Kuno)', '')
s = s.replace('beraksara Kawi', 'beraksara Malesung').replace('angka Kawi', 'angka biasa')
s = s.replace('Alih aksara Kawi', 'Alih aksara Malesung').replace('aksara Kawi', 'aksara Malesung').replace('Aksara Kawi', 'Aksara Malesung')
s = s.replace('/kawi/', '/malesung/').replace('aksara-kawi', 'aksara-malesung').replace('dokumen-kawi', 'dokumen-malesung')
s = s.replace('kaw-Kawi', 'tnt').replace('kaw-Latn', 'tnt-Latn').replace('"inLanguage": ["id", "kaw"]', '"inLanguage": ["id", "tnt"]')

sisa = re.findall(r'.{0,50}(?:Kawi|kawi|[\U00011F00-\U00011F5F]|prasasti|Śaka|ejaan ilmiah|pasangan).{0,30}', s)
assert not sisa, sisa
assert not re.search(r'Gayo|LutTawar|E140', s), re.findall(r'.{30}(?:Gayo|LutTawar|E140).{30}', s)[:5]
os.makedirs(os.path.dirname(TUJUAN), exist_ok=True)
open(TUJUAN, 'w', encoding='utf-8').write(s)
print('selesai', len(s))

# Fitur bersama (urungkan, pengaturan halaman, seret blok, cari, tanpa internet): berkas yang sama dengan Dokumen Kawi
import shutil
for nama in ('fitur.js', 'sw.js'):
    shutil.copy(os.path.join(os.path.dirname(SUMBER), nama), os.path.join(os.path.dirname(TUJUAN), nama))
import versi
versi.pasang()
