#!/usr/bin/env python3
"""Elenco di tutti i testi descrittivi dei programmi, in un solo file da leggere e da cercare.

In «Calcoli elettrici» quasi tutte le descrizioni sono nascoste finché non si preme «Descrizioni» o non si passa su una «i»:
è facile cambiare un calcolo o un campo e lasciare vecchia la frase che lo spiega. Questo script le raccoglie tutte dal
sorgente (paragrafi di descrizione, nuvolette delle «i», dei pulsanti e delle verifiche, descrizioni dei campi e dei moduli,
note dei relè, pagina «Norme e formule», descrizioni delle tabelle di «Gestione curve») e le scrive in `prove/descrizioni.txt`.

    python3 prove/descrizioni.py                    riscrive prove/descrizioni.txt
    python3 prove/descrizioni.py --verifica         termina con 1 se prove/descrizioni.txt non è aggiornato
    python3 prove/descrizioni.py --cerca neutro PE  elenca le descrizioni che contengono tutte le parole

Regola: a ogni modifica di un calcolo, di un campo o di un nome si cercano qui le parole di ciò che è cambiato e si
correggono le frasi; poi si riscrive il file, così la differenza delle descrizioni si vede accanto a quella del codice.
Non serve il browser: legge solo i file .html.
"""
import html, os, re, sys

QUI = os.path.dirname(os.path.abspath(__file__))
RADICE = os.path.dirname(QUI)
FILE = ['Calcoli_elettrici.html', 'Gestione_curve.html', 'Manutenzione.html']
USCITA = os.path.join(QUI, 'descrizioni.txt')

def testo(x):
    """Testo senza tag, con le entità risolte e gli spazi ridotti a uno."""
    x = re.sub(r'<br\s*/?>', ' ', x)
    x = re.sub(r'<[^>]+>', '', x)
    return re.sub(r'\s+', ' ', html.unescape(x)).strip()

def stringa_js(s, i):
    """La stringa JavaScript che comincia in s[i] (apice, virgolette o accento grave): contenuto e posizione dopo la chiusura."""
    q = s[i]; j = i + 1; out = []
    while j < len(s) and s[j] != q:
        if s[j] == '\\' and j + 1 < len(s): out.append(s[j + 1]); j += 2
        else: out.append(s[j]); j += 1
    return ''.join(out), j + 1

def blocco(s, nome):
    """Il valore letterale di «const NOME=…» fino alla parentesi che lo chiude, saltando le stringhe."""
    m = re.search(r'\b(?:const|let|var)\s+' + re.escape(nome) + r'\s*=\s*', s) or re.search(r'\b' + re.escape(nome) + r'\s*=\s*(?=[{\[])', s)
    if not m: return '', 0
    i = m.end(); apre = s[i]; chiude = {'{': '}', '[': ']'}.get(apre)
    if not chiude: return '', 0
    n = 0; j = i
    while j < len(s):
        c = s[j]
        if c in '"\'`': _, j = stringa_js(s, j); continue
        if c == apre: n += 1
        elif c == chiude:
            n -= 1
            if n == 0: return s[i:j + 1], i
        j += 1
    return '', 0

def raccogli(s):
    """Elenco (posizione, tipo, testo) di tutte le descrizioni del file."""
    voci = []
    corpo = s.find('<body'); corpo = corpo if corpo >= 0 else 0
    # paragrafi e riquadri di descrizione scritti nella pagina
    for m in re.finditer(r'<(p|div|span)\b[^>]*\bclass="([^"]*(?<![\w-])(?:hint|dsc|note|mini|foot|credit)(?![\w-])[^"]*)"[^>]*>(.*?)</\1>', s, flags=re.S):
        cl = m.group(2).split()
        k = next((c for c in ('hint', 'dsc', 'note', 'mini', 'foot', 'credit') if c in cl), None)
        if k and m.start() >= corpo and len(testo(m.group(3))) > 3: voci.append((m.start(), {'hint': 'descrizione', 'dsc': 'descrizione', 'note': 'nota', 'mini': 'nota', 'foot': 'piede', 'credit': 'piede'}[k], testo(m.group(3))))
    # pagina «Norme e formule»
    a = s.find('<footer'); b = s.find('</footer>')
    if a >= 0 and b > a:
        for m in re.finditer(r'<(p|h3|h4|div|summary|li|td)\b([^>]*)>((?:(?!<(?:p|div|h3|h4|ul|ol|table|tr|details)\b).)*?)</\1>', s[a:b], flags=re.S):
            if re.search(r'class="[^"]*\b(hint|dsc|note|mini|foot|credit)\b', m.group(2)): continue
            t = testo(m.group(3))
            if len(t) > 3: voci.append((a + m.start(), 'norme e formule', t))
    # nuvolette: «i» dei campi, pulsanti e titoli
    for at, tipo in (('data-tip', 'i'), ('data-tt', 'nuvoletta'), ('title', 'nuvoletta'), ('placeholder', 'segnaposto')):
        for m in re.finditer(r'[\s"\'`]' + at + r'="([^"]*)"', s):
            if m.group(1).strip() and m.start() >= corpo: voci.append((m.start(), tipo, testo(m.group(1))))
    # nuvolette delle verifiche e descrizioni delle tabelle: proprietà con una stringa
    for m in re.finditer(r'\b(tip|desc|h)\s*:\s*(?=["\'`])', s):
        t, fine = stringa_js(s, m.end())
        if m.group(1) == 'h' and len(t) < 25: continue
        if t.strip() and m.start() >= corpo: voci.append((m.start(), {'tip': 'verifica', 'desc': 'tabella', 'h': 'relè'}[m.group(1)], testo(t)))
    # descrizioni dei moduli e dei campi senza «i»
    for nome, tipo in (('MOD_DESC', 'modulo'), ('FLD_DESC', 'campo'), ('FLD_LP', 'campo')):
        b, pos = blocco(s, nome)
        if not b: continue
        if b[0] == '{':
            for m in re.finditer(r'(?:"([^"]+)"|([A-Za-z_]\w*))\s*:\s*(?=["\'`])', b):
                t, _ = stringa_js(b, m.end())
                voci.append((pos + m.start(), tipo + ' ' + (m.group(1) or m.group(2)), testo(t)))
        else:
            for m in re.finditer(r'\[\s*"((?:[^"\\]|\\.)*)"\s*,\s*(?=")', b):
                t, _ = stringa_js(b, m.end())
                voci.append((pos + m.start(), tipo + ' ' + m.group(1), testo(t)))
    voci.sort(key=lambda v: v[0])
    return voci

def elenco():
    righe = ['Descrizioni dei programmi · scritto da prove/descrizioni.py: non si modifica a mano.',
             'A ogni modifica di un calcolo, di un campo o di un nome: cercare qui le parole di ciò che è cambiato, correggere le frasi nel programma, riscrivere il file.', '']
    for f in FILE:
        p = os.path.join(RADICE, f)
        if not os.path.exists(p): continue
        voci = raccogli(open(p, encoding='utf-8').read())
        visti = {}; ordine = []
        for _, tipo, t in voci:
            t = re.sub(r'versione \d+(?:\.\d+)+', 'versione …', t)   # il numero di versione cambia a ogni modifica: non è una descrizione
            if len(t) < 4: continue
            k = (tipo, t)
            if k in visti: visti[k] += 1
            else: visti[k] = 1; ordine.append(k)
        righe.append('=== %s · %d descrizioni ===' % (f, len(ordine))); righe.append('')
        for k in ordine:
            righe.append('[%s] %s%s' % (k[0], k[1], ' (×%d)' % visti[k] if visti[k] > 1 else ''))
        righe.append('')
    return '\n'.join(righe).rstrip('\n') + '\n'

def main():
    a = sys.argv[1:]
    nuovo = elenco()
    if a and a[0] == '--cerca':
        parole = [w.lower() for w in a[1:]]; n = 0; f = ''
        for r in nuovo.split('\n'):
            if r.startswith('=== '): f = r; continue
            if r.startswith('[') and all(w in r.lower() for w in parole):
                if f: print(f); f = ''
                print(r); print(); n += 1
        print('%d descrizioni con: %s' % (n, ' '.join(a[1:]))); return 0
    if a and a[0] == '--verifica':
        vecchio = open(USCITA, encoding='utf-8').read() if os.path.exists(USCITA) else ''
        if vecchio == nuovo: print('descrizioni.txt è aggiornato (%d righe)' % nuovo.count('\n')); return 0
        v = set(vecchio.split('\n')); n = set(nuovo.split('\n'))
        for r in sorted(n - v): print('+ ' + r[:300])
        for r in sorted(v - n): print('- ' + r[:300])
        print('descrizioni.txt non è aggiornato: %d righe nuove, %d tolte. Rileggere le frasi cambiate e riscrivere il file con «python3 prove/descrizioni.py».' % (len(n - v), len(v - n))); return 1
    open(USCITA, 'w', encoding='utf-8').write(nuovo)
    print('scritto %s: %d righe, %d kB' % (USCITA, nuovo.count('\n'), len(nuovo.encode('utf-8')) // 1024)); return 0

if __name__ == '__main__':
    sys.exit(main())
