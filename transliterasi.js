/*!
 * Alih aksara Malesung: mesin alih aksara Latin ⇄ aksara Malesung (Minahasa)
 * © 2026 Mahesa Muhammad Elba
 * https://aksara.terus.in/malesung
 */
// Aksara Malesung dipakai untuk bahasa-bahasa Minahasa (Tontemboan, Tombulu, Tonsea, Tolour) di Sulawesi Utara.
// Pedoman "Aksara Malesung: Sebuah Pedoman Singkat" membagi tiga sistem:
//  - Niawesang (bawaan): alfabet 26 huruf seperti huruf Latin, ditambah huruf ng. Huruf F J Q V W X Z dibentuk dari
//    huruf asal yang diberi titik atau garis.
//  - Ruangapulu: alfabet 20 huruf (A B/W C D E G H I K L M N NG O P R S T U Y). Huruf asing ditulis dengan huruf
//    terdekat: f, v → p; j → dc; q → k; x → ks; z → s; w sama dengan b.
//  - Abadaga: suku kata (76 huruf) yang diperkenalkan kembali oleh H. M. Taulu (1980): 5 vokal, 14 baris konsonan ×
//    5 vokal, dan ng. Konsonan mati ditulis dengan suku kata -e ditambah tanda mati (garis bawah) dari font ini.
// Aksara ini BELUM ada di Unicode: hurufnya ditaruh di Area Penggunaan Pribadi U+E240–U+E2AF dan hanya tampil dengan
// font Pinawetengan. Angka dan tanda baca tetap Latin. Ketik ^ (atau ') untuk memisahkan, misalnya n^g = n + g.
(function (root) {
  const VOKAL = ['a', 'e', 'i', 'o', 'u'];
  const KONSONAN = ['b', 'd', 'g', 'h', 'k', 'm', 'n', 'p', 'r', 's', 't', 'l', 'y', 'c'];
  const ABJAD = 'abcdefghijklmnopqrstuvwxyz'.split('');
  const ch = n => String.fromCharCode(n);

  // Abadaga
  const AB = {};
  VOKAL.forEach((v, i) => { AB[v] = ch(0xE240 + i); });
  KONSONAN.forEach((k, ki) => VOKAL.forEach((v, vi) => { AB[k + v] = ch(0xE245 + ki * 5 + vi); }));
  AB.ng = ch(0xE28B);
  const MATI = ch(0xE28C);
  // Niawesang dan Ruangapulu (Ruangapulu memakai sebagian huruf Niawesang)
  const NW = {};
  ABJAD.forEach((h, i) => { NW[h] = ch(0xE290 + i); });
  NW.ng = ch(0xE2AA);

  const TURUNAN = { f: 'p', j: 'g', q: 'k', v: 'p', w: 'b', x: 'k', z: 's' };
  const SERAPAN = { f: 'p', v: 'p', j: 'dc', q: 'k', x: 'ks', z: 's', w: 'b' };
  const SISTEM = {
    niawesang: { nama: 'Niawesang', ket: 'alfabet 26 huruf' },
    ruangapulu: { nama: 'Ruangapulu', ket: 'alfabet 20 huruf' },
    abadaga: { nama: 'Abadaga', ket: 'suku kata' }
  };
  const KUNCI = 'aksara-malesung-sistem';
  let sistem = 'niawesang';
  try { const v = root.localStorage && root.localStorage.getItem(KUNCI); if (v && SISTEM[v]) sistem = v; } catch (e) {}
  function aturSistem(s, simpan = true) {
    if (SISTEM[s]) {
      sistem = s;
      if (simpan) try { root.localStorage && root.localStorage.setItem(KUNCI, s); } catch (e) {}
    }
    return sistem;
  }

  const TOKEN = /\^|ng|[a-z]|[\s\S]/gi;

  function siapkan(teks) {
    return String(teks).normalize('NFC')
      .replace(/[ŋŊ]/g, m => m === 'Ŋ' ? 'Ng' : 'ng')
      .replace(/[éèêëēĕə]/g, 'e').replace(/[ÉÈÊËĒĔƏ]/g, 'E')
      .replace(/[ôōòóö]/g, 'o').replace(/[ÔŌÒÓÖ]/g, 'O').replace(/[āàâá]/g, 'a').replace(/[ĀÀÂÁ]/g, 'A')
      .replace(/[īìîí]/g, 'i').replace(/[ĪÌÎÍ]/g, 'I').replace(/[ūùûúü]/g, 'u').replace(/[ŪÙÛÚÜ]/g, 'U')
      .replace(/[ñ]/g, 'ny').replace(/[Ñ]/g, 'Ny')
      .replace(/[’‘`]/g, "'");
  }
  const latinRapi = t => t.replace(/\^/g, '');

  // Token huruf: buang pemisah ^ dan tanda petik di antara n dan g
  function token(teks, spasi) {
    let t = siapkan(teks).match(TOKEN) || [];
    if (!spasi) t = t.filter(x => !(x === ' ' || x === '\t' || x === '\u00a0'));
    const out = [];
    for (let i = 0; i < t.length; i++) {
      if (t[i] === '^') { out.push({ pisah: true }); continue; }
      if (t[i] === "'" && /^n$/i.test(t[i - 1] || '') && /^g/i.test(t[i + 1] || '')) { out.push({ pisah: true }); continue; }
      out.push({ x: t[i], k: t[i].toLowerCase() });
    }
    return out;
  }

  function alfabet(t, ruang) {
    const seg = [];
    for (const u of t) {
      if (u.pisah) continue;
      const { x, k } = u;
      if (k === 'ng') seg.push({ a: NW.ng, l: x, k: 'huruf ng' });
      else if (ruang && k in SERAPAN) {
        const g = SERAPAN[k];
        seg.push({ a: [...g].map(h => NW[h]).join(''), l: x, k: k === 'w' ? 'huruf b/w' : `huruf ${k} tidak ada di Ruangapulu, ditulis ${g}` });
      }
      else if (k in NW) {
        const v = VOKAL.includes(k);
        seg.push({ a: NW[k], l: x, k: v ? `huruf vokal ${k}` : TURUNAN[k] ? `huruf ${k}, turunan huruf ${TURUNAN[k]}` : `huruf ${k}` });
      }
      else seg.push({ a: x, l: x, k: '' });
    }
    return seg;
  }

  function abadaga(t) {
    // Ganti huruf asing dulu, sambil mengingat huruf aslinya untuk bacaan Latin
    const u = [];
    for (const v of t) {
      if (v.pisah) { u.push(v); continue; }
      if (v.k in SERAPAN) {
        const g = SERAPAN[v.k];
        [...g].forEach((h, i) => u.push({ x: i === 0 ? v.x : '', k: h, asal: v.k }));
      } else u.push(v);
    }
    const seg = [];
    for (let i = 0; i < u.length; i++) {
      const v = u[i];
      if (v.pisah) continue;
      const catatan = v.asal ? ` (${v.asal} ditulis ${SERAPAN[v.asal]})` : '';
      if (v.k === 'ng') { seg.push({ a: AB.ng, l: v.x, k: 'huruf ng' }); continue; }
      if (VOKAL.includes(v.k)) { seg.push({ a: AB[v.k], l: v.x, k: `huruf vokal ${v.k}` }); continue; }
      if (KONSONAN.includes(v.k)) {
        const n = u[i + 1];
        if (n && !n.pisah && VOKAL.includes(n.k)) {
          seg.push({ a: AB[v.k + n.k], l: v.x + n.x, k: `suku kata ${v.k}${n.k}${catatan}` });
          i++;
        } else {
          seg.push({ a: AB[v.k + 'e'] + MATI, l: v.x, k: `konsonan mati ${v.k}: suku kata ${v.k}e dengan tanda mati${catatan}` });
        }
        continue;
      }
      seg.push({ a: v.x, l: v.x, k: '' });
    }
    return seg;
  }

  // Memecah teks menjadi huruf: [{a: aksara, l: bacaan Latin, k: keterangan}]
  function analisis(teks, { spasi = true, sistem: s } = {}) {
    const pilih = SISTEM[s] ? s : sistem;
    const t = token(teks, spasi);
    if (pilih === 'abadaga') return abadaga(t);
    return alfabet(t, pilih === 'ruangapulu');
  }

  function alihAksara(teks, opsi) {
    return analisis(teks, opsi).map(s => s.a).join('');
  }

  // Aksara → Latin, untuk ketiga sistem. Huruf n yang diikuti g diberi tanda petik (n'g) agar tidak terbaca ng.
  // Awal kalimat diberi huruf kapital.
  const BALIK = {};
  for (const [l, a] of Object.entries(NW)) BALIK[a] = l;
  for (const [l, a] of Object.entries(AB)) BALIK[a] = l;
  function balik(teks) {
    const c = [...String(teks).normalize('NFC')];
    let out = '';
    for (let i = 0; i < c.length; i++) {
      if (c[i] === MATI) continue;
      let l = BALIK[c[i]] ?? c[i];
      if (c[i + 1] === MATI && l.length === 2 && l !== 'ng') l = l[0];
      if (/n$/.test(out) && l !== c[i] && /^g/.test(l) && BALIK[c[i - 1] === MATI ? c[i - 2] : c[i - 1]] !== undefined && !/ng$/.test(out)) out += "'";
      out += l;
    }
    return out.replace(/(^|[.!?]\s*|\n\s*)(\p{Ll})/gu, (m, a, b) => a + b.toUpperCase());
  }

  const TENTANG = Object.freeze({
    nama: 'Alih aksara Malesung',
    pembuat: 'Mahesa Muhammad Elba',
    situs: 'https://aksara.terus.in/malesung',
    hakCipta: '© 2026 Mahesa Muhammad Elba'
  });

  root.AksaraMalesung = {
    alihAksara, analisis, balik, siapkan, latinRapi, aturSistem,
    get sistem() { return sistem; },
    AB, NW, MATI, VOKAL, KONSONAN, ABJAD, TURUNAN, SERAPAN, SISTEM, TENTANG
  };
  if (typeof module !== 'undefined') module.exports = root.AksaraMalesung;
})(typeof window !== 'undefined' ? window : globalThis);
