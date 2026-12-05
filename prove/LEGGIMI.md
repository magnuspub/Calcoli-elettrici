# Prove di regressione di Calcoli elettrici

Servono a capire se una versione nuova di `Calcoli_elettrici.html` dà gli stessi risultati di quella di riferimento.

## Cosa c'è

- `casi/` — 167 casi campione nel formato di «Salva» (si possono aprire anche a mano con «Apri»):
  45 di cortocircuito, 4 di linee a monte dei trasformatori, 4 di trasformatori in serie, 4 di fattori di tensione per livello, 5 di neutro e PE separati, 11 di fusibili, 13 di interruttori, 19 di coordinamento delle protezioni, 23 di protezioni MT,
  4 di verifica quadro, 4 di quadri elettrici, 2 di sezionatori dalla banca dati, 5 di guasto a terra MT, 3 di relazioni tra grandezze, 5 di rischio da fulmine.
  I primi 77 sono stati salvati con la versione 0.1.15: riaperti dalle versioni successive provano anche che
  i file vecchi danno gli stessi risultati.
  Dalla 0.1.25 il guasto fase-terra si calcola dalla sezione N/PE e dal rapporto X0/X dei cavi: i casi con cavi e
  fase-terra sono stati riscritti con quei campi, mentre `cc42` resta nel formato precedente, con la scheda «Guasto fase-terra», per
  provare l'apertura dei file vecchi.
  Dalla 0.2.0 la pagina è divisa in moduli numerati: sorgente, trasformatori, linee, motori, fusibili e interruttori sono
  componenti del modulo «Impianto», e i grafici di fusibili e interruttori stanno nel modulo «Coordinamento protezioni».
  Dalla 0.2.31 i casi `qd…` provano i quadri elettrici messi nello schema: le caratteristiche minime compaiono nel modulo
  «Verifica quadro». Dalla stessa versione, dopo l'apertura di un file il programma ricalcola tutto con i dispositivi al loro
  posto: nei casi `co…` la corrente di picco condizionata c'è subito, senza attendere una modifica.
  Dalla 0.2.37 i casi `lm…` provano le linee a monte dei trasformatori (righe delle linee con il campo `lv` = 0): con il cavo
  dalla sorgente e quello del primario, con due trasformatori in parallelo e i motori, senza trasformatori, con motori in punti diversi.
  Dalla 0.2.38 i casi `ts…` provano i trasformatori in serie (campo `st` di ogni trasformatore, livello `lv` di ogni linea): alta, media e
  bassa tensione con linee a ogni livello, un parallelo nel secondo stadio con cavi di ramo e motori, un motore sul livello intermedio,
  tre stadi fino a un trasformatore BT/BT. Dalla stessa versione il PDF dei casi con più trasformatori riporta anche il campo «Collegamento».
  Dalla 0.2.39 i casi `cf…` provano i fattori di tensione per livello (campi `cfacQ` e `cfacQmin` per la rete, `cmx` e `cmn` del primo
  trasformatore di uno stadio per il livello che alimenta) e la correzione KT con il c max del livello a valle del trasformatore. Dalla
  stessa versione il PDF e il foglio Excel dei casi con sorgente e trasformatore riportano i fattori del livello della rete.
  Dalla 0.2.42 nel Coordinamento trasformatori e motori si scelgono con una levetta ciascuno (`trasformatoriEsclusi` e `motoriEsclusi`
  nel modulo, come in Protezioni MT) e l'inserzione è la somma dei trasformatori accesi: i casi `ct…` provano il parallelo con tutti i
  trasformatori accesi e un interruttore sul ramo, un trasformatore e un motore spenti, i trasformatori in serie. I casi precedenti
  hanno ancora la scelta di un solo trasformatore e di un solo motore (`trasformatore`, `motore`): riaperti lasciano acceso solo quello
  e danno gli stessi risultati. Dalla stessa versione il tempo massimo di interruzione è scritto in millisecondi nei fogli Excel.
  Dalla 0.2.43 ogni cavo ha la sezione del neutro (`Sn`) e quella del PE (`Spe`), vuote = sezioni della CEI 64-8, e in ogni punto di bassa
  tensione ci sono due guasti monofase, fase-neutro (`ln`) e fase-PE (`le`): i casi `np…` provano le sezioni della norma con le verifiche
  della linea, neutro a piena sezione e PE ridotto con il cavo al secondario e i motori, un tratto senza neutro, la fornitura trifase in
  bassa tensione con la corrente fase-neutro della rete (`Ik1Q`), i trasformatori in serie. I casi precedenti hanno un solo campo: all'apertura
  vale per tutti e due e il vuoto diventa 0, quindi danno gli stessi risultati (cambiano i nomi dei riquadri e le note).
  Dalla 0.2.44 il sezionatore generale di un quadro si sceglie dalla banca dati `SW_DB` (campo `sTipo` del quadro): i casi `sz…` provano
  un tipo manuale a 4 poli e un motorizzato con la sola Icw a tempo breve, accanto a un quadro con i dati scritti a mano. La tabella
  `SW_DB` entra nell'impronta della banca dati.
  Dalla 0.2.45 per le sbarre principali e derivate di un quadro si sceglie un ripartitore dalla banca dati `RP_DB` (campi `bTipo`, `d1Tipo`…):
  i casi `rp…` provano un compatto sulle principali con una morsettiera e un kit (picco n·Icw) sulle derivate, e a 690 V un ripartitore
  oltre la sua tensione e sotto la corrente del quadro, accanto a un Unifix H e a un quadro con i dati scritti a mano. Il caso `rp03` prova la corrente
  nominale dei ripartitori delle sbarre derivate rispetto al dispositivo a monte.
  Dalla 0.2.48, secondo la IEC 60909-0:2026 (8.1 e 8.2), i rami in parallelo uguali non fanno rete magliata: i casi `ru…` provano due rami
  uguali con i metodi B e C e due rami che differiscono solo per un cavo; nei punti di ramo Ith usa il fattore m del punto. Il caso `cc39`
  conserva il nome, ma i suoi due trasformatori uguali ora danno il picco senza il fattore 1,15. Anche `RP_DB`
  entra nell'impronta della banca dati.
  Dalla 0.2.49 la scheda di una protezione mostra solo quello che il relè scelto ha (tabella `PMT_CAP`, che entra nell'impronta della banca dati):
  i casi `rf…` provano il relè ABB REF610 con le sue curve IEEE, RI e RD, i 30 ms sommati alle curve dipendenti e, nel caso `rf03`, un file con
  regolazioni fuori campo o che il relè non ha (curva non prevista, soglia 67N, direzione, seconda armonica, tempo minimo): i valori non vengono
  toccati e sono segnalati sotto le soglie. Per lo stesso motivo i casi `pm04` e `pm10`, scritti prima, ora riportano la nota sulla curva non prevista.
  Dalla 0.2.50 l'NA016 segue il manuale anche nel limite di misura (40 In) e nella quota fissa dell'errore sulle soglie (1 % di In): i casi `na…`
  provano la curva che si ferma a 40 In, la fascia e la verifica di precisione con la quota fissa, e la quota azzerata o messa su un relè generico.
  I casi `pm02`, `pm10`, `pm14` e `pm15`, scritti prima e senza quel campo, prendono la quota fissa del relè: la loro fascia è più larga di prima.
  Dalla 0.2.55 la curva di avviamento dei motori ha il picco iniziale (campo «co_kpk», predefinito 2, per 20 ms): i casi `sm…` provano il picco oltre la
  soglia magnetica, il picco tolto (k_p = 1) e un picco ridotto con un fusibile aM. I casi scritti prima con i motori prendono il valore predefinito.
  Dalla 0.2.56 durata dell'avviamento e picco iniziale sono campi di ogni motore («tavv», «kp»): il caso `md01` ha due motori con valori diversi.
  I casi scritti prima hanno «co_tavv» e «co_kpk» nel Coordinamento (o «cb_tavv», «fu_tavv»): all'apertura passano a tutti i motori, con gli stessi risultati.
  Dalla 0.2.58 in Protezioni MT fusibili e interruttori a valle di un trasformatore sono riportati alla MT con il suo rapporto di targa e le loro curve
  si fermano alla corrente di cortocircuito massima del punto: il caso `pb01` ha il secondario a 420 V, il caso `pb02` due interruttori con la curva di
  catalogo oltre la Ik del punto. Nei casi `pm07`, `pm08` e `co04`, scritti prima, cambiano solo la fine delle curve e la legenda.
  Dalla 0.2.59 con più motori accesi l'avviamento è contemporaneo: i casi `md01` e `ct02`, scritti prima, ora hanno una sola curva somma
  (in `md01` con due gradini, per le due durate di avviamento).
  I casi più vecchi sono scritti sulla struttura di prima (componenti nel cortocircuito, coppia A/B, correnti e sezioni a
  mano): il programma li apre ancora e li converte, quindi continuano a valere. I casi `co…` usano la struttura nuova:
  elenchi liberi, posizione di ogni dispositivo, circuito preso dalla sequenza, collegamenti tra moduli.
- `riferimento.json` — i risultati della versione di riferimento per ogni caso, più l'impronta della banca dati
  (tabelle, tre fusibili per famiglia, due interruttori per serie).
- `prova.py` — apre ogni caso nel programma, raccoglie i risultati e li confronta con il riferimento.
- `impronta.js` — che cosa viene raccolto da ogni modulo. Per i casi di fusibili e interruttori raccoglie da solo anche il
  modulo «Coordinamento protezioni».
- `banca.js` — che cosa viene raccolto della banca dati.
- `genera_casi.py` — come sono stati costruiti i casi; per aggiungerne si usa `--solo prefisso`, che scrive
  solo i casi nuovi e lascia gli altri come sono.
- `fumetti.py` — controllo a parte, non legato al riferimento: apre tutte le nuvolette delle descrizioni a varie
  larghezze di finestra e verifica che compaiano, con il testo giusto, dentro la finestra.

## Senza Python

Le stesse prove si eseguono anche da `Manutenzione.html`, scheda «Prove»: i casi girano nel browser e vengono
confrontati con `riferimento.json`. Manca solo il ricalcolo dei fogli Excel con LibreOffice, che resta a `prova.py --excel`.

## Cosa viene confrontato

Per ogni modulo del caso:

- **risultati**: i riquadri, le verifiche con il loro esito, le tabelle e le note mostrate a schermo, e i valori
  interni a dieci cifre (correnti, impedenze, curve, margini); per il cortocircuito anche le correnti massime
  e minime di ogni punto della catena;
- **esportazioni**: il contenuto dei fogli Excel (compreso il foglio «Punti») e del PDF; con `--excel` anche
  i valori dei fogli ricalcolati da LibreOffice, cioè le formule esportate rifatte da un altro programma;
- **aspetto**: legende e geometria dei grafici.

## Come si usa

    python3 prove/prova.py                 confronto con il riferimento (circa 40 secondi)
    python3 prove/prova.py --excel         anche il ricalcolo dei fogli Excel
    python3 prove/prova.py altro.html      confronto di un altro file
    python3 prove/prova.py --solo cc,pm    solo i casi il cui nome inizia così
    python3 prove/prova.py --aggiorna --excel    riscrive il riferimento

Servono Python con Playwright e Chromium; per `--excel` anche LibreOffice e openpyxl.

Il comando elenca i casi diversi con il valore di riferimento e quello attuale, e termina con 1 se cambiano
risultati o valori.

## Le nuvolette delle descrizioni

Dalla 0.2.26 ogni descrizione compare passando sul nome, in un'unica nuvoletta che il programma mette vicino al
nome. Le «i» restano nella pagina senza ingombro, per la tastiera: `fumetti.py` le mette a fuoco una per una e
misura dove finisce la nuvoletta, confrontando due immagini della pagina (prima e con la nuvoletta aperta). Segnala
quelle che non compaiono, quelle con un testo diverso da quello della «i», quelle che escono dalla finestra e
quelle che allargano la pagina.

    python3 prove/fumetti.py                                   larghezze abituali (da 320 a 1400 px)
    python3 prove/fumetti.py --largh 390                       solo una larghezza
    python3 prove/fumetti.py --caso prove/casi/cc40_....json   apre prima un caso, per avere più campi a video
    python3 prove/fumetti.py --salva /tmp/fumetti              salva l'immagine di quelli che non vanno

Servono Python con Playwright, Chromium e Pillow. Con un caso ricco di righe (trasformatori, cavi, motori) i
nuvolette controllate sono circa 150; senza, una decina in meno. Il comando termina con 1 se almeno una non va.

Va eseguito dopo le modifiche all'aspetto della pagina: `prova.py` non se ne accorge, perché confronta i risultati
e non la posizione delle nuvolette.

## Quando cambia qualcosa

Una differenza non è per forza un errore: può essere una correzione voluta. In quel caso si controlla che le
differenze siano solo quelle attese e si riscrive il riferimento con `--aggiorna --excel`, nella stessa modifica
che cambia il programma.
