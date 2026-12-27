# Alih Aksara Malesung

Kode sumber situs **[aksara.terus.in/malesung](https://aksara.terus.in/malesung/)**: alat gratis untuk menulis aksara Malesung, aksara yang dikaitkan dengan orang Minahasa di Sulawesi Utara.

Aksara Malesung dikenal kembali lewat buku sejarawan Minahasa Hersevien M. Taulu (1980), *Sejarah terciptanya Watu Pinawetengan dan piagam-piagamnya*. Keasliannya sebagai aksara kuno masih belum jelas. Pedoman *Aksara Malesung: Sebuah Pedoman Singkat* membaginya menjadi tiga sistem, dan ketiganya ada di situs ini:

- **Niawesang** (bawaan): alfabet 26 huruf seperti huruf Latin, ditambah huruf ng. Huruf F J Q V W X Z dibentuk dari huruf asal yang diberi titik atau garis.
- **Ruangapulu**: alfabet 20 huruf. f dan v ditulis p, j ditulis dc, q ditulis k, x ditulis ks, z ditulis s, dan w sama dengan b.
- **Abadaga**: 76 huruf suku kata (5 vokal, 14 konsonan × 5 vokal, dan ng). Konsonan mati ditulis dengan suku kata -e ditambah tanda mati (garis bawah).

Aksara Malesung **belum ada di Unicode**. Hurufnya ditaruh di Area Penggunaan Pribadi (Private Use Area) dan hanya tampil dengan font **Pinawetengan** buatan situs ini. Di perangkat tanpa font itu, teks yang disalin tampil sebagai kotak.

- **Alih aksara**: ubah tulisan Latin ke aksara Malesung dan sebaliknya, dengan pilihan sistem.
- **Editor gambar**: jadikan tulisan sebagai gambar untuk media sosial.
- **Dokumen**: tulis dokumen beraksara Malesung, sisipkan gambar, lalu cetak atau simpan PDF.
- **Kata-kata Minahasa**: semboyan, batu, tari, musik, dan tradisi dari tanah Minahasa.

## Font Pinawetengan

| Kode | Huruf |
|---|---|
| U+E240–U+E244 | vokal Abadaga a, e, i, o, u |
| U+E245–U+E28A | suku kata Abadaga: U+E245 + 5 × konsonan + vokal (konsonan b d g h k m n p r s t l y c, vokal a e i o u) |
| U+E28B | ng (Abadaga) |
| U+E28C | tanda mati (tanda gabung di bawah huruf) |
| U+E290–U+E2A9 | huruf Niawesang a–z (Ruangapulu memakai sebagian huruf ini) |
| U+E2AA | ng (Niawesang) |

Bentuk hurufnya digambar dengan goresan sendiri, mengikuti tabel Abadaga, huruf Ruangapulu, dan huruf Niawesang dalam pedoman *Aksara Malesung: Sebuah Pedoman Singkat* (penulis tidak disebut). Beberapa suku kata Abadaga yang dalam pedoman itu bentuknya kembar (BA/BE/BO, GA/GE/GO, HA/HE, KA/KE/KO, KI/KU, ME/MO, LE/LO, SA/SE, CA/CE) dibedakan mengikuti tabel H. M. Taulu yang digambar ulang Christopher Miller (2011), [Unicode Technical Note #35](https://www.unicode.org/notes/tn35/), Tabel 19. HA dan HE dibedakan dengan titik, dan tanda mati adalah tambahan font ini. Fontnya dibangun oleh `_alat/buat-font.py` dengan FontForge (`fontforge -lang=py -script _alat/buat-font.py`). Rentang U+E240 dipilih agar tidak bertabrakan dengan font buatan situs ini yang lain di Area Penggunaan Pribadi (U+E000–U+E234).

## Cara kerja

Situs ini hanya berisi HTML, CSS, dan JavaScript biasa. Mesin alih aksara ada di `transliterasi.js` (`AksaraMalesung.alihAksara(teks, { sistem })`, `AksaraMalesung.analisis(teks)`, `AksaraMalesung.balik(aksara)`, `AksaraMalesung.aturSistem('niawesang' | 'ruangapulu' | 'abadaga')`). `index.html` dibangun oleh `_alat/buat-malesung.py` dari halaman [Alih Aksara Jawa](https://github.com/mahessassin/jawa), dan `dokumen/index.html` oleh `_alat/buat-dokumen.py` dari halaman Dokumen [Alih Aksara Kawi](https://github.com/mahessassin/kawi). Ubah skrip itu, jangan berkas HTML-nya langsung. Semua pengolahan teks terjadi di browser pengguna.

## Lisensi

- **Kode program**: MIT
- **Materi dan tulisan**: CC BY-NC-SA 4.0
- **Font Pinawetengan**: SIL Open Font License 1.1

Rinciannya ada di [LICENSE](LICENSE).

Dibuat oleh **Mahesa Muhammad Elba**.
