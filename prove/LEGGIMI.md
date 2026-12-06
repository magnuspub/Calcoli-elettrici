# Prove di regressione di Calcoli elettrici

Servono a capire se una versione nuova di `Calcoli_elettrici.html` dà gli stessi risultati di quella di riferimento.

## Cosa c'è

- `casi/` — 97 casi campione nel formato di «Salva» (si possono aprire anche a mano con «Apri»):
  20 di cortocircuito (16 `cc`, 3 `ru` e 1 `pr`), 4 di linee a monte dei trasformatori, 2 di trasformatori in serie, 1 di fattori di tensione per livello, 4 di neutro e PE (3 `np` e 1 `nm`), 3 di fusibili, 5 di interruttori,
  20 di coordinamento delle protezioni (`co`, `ct`, `sm`, `md`, `ma`), 20 di protezioni MT (`pm`, `pb`, `rf`, `na`), 1 di verifica quadro, 3 di quadri elettrici, 1 di sezionatori dalla banca dati, 3 di ripartitori,
  4 di guasto a terra MT (`mt`, `ut`), 3 di relazioni tra grandezze, 3 di rischio da fulmine.
  32 sono ancora quelli salvati con le versioni dalla 0.1.14 alla 0.1.16: riaperti dalle versioni successive provano anche che
  i file vecchi danno gli stessi risultati.
  Fino alla 0.2.59 i casi erano 172 (167 pubblicati, più cinque scritti per la 0.2.60). Nella 0.2.60 ne sono stati tolti 75 che non aggiungevano codice
  eseguito: misurando con il profiler di Chromium quale parte del programma esegue ogni caso (apertura e raccolta dei risultati, a blocchi), i 97 rimasti
  eseguono tutto il codice che eseguivano i 172. Sono stati tenuti comunque, anche se il loro codice è già coperto, i casi che fissano una regola o un
  confronto con la norma: `ru01`, `ru02`, `ru03`, `md01`, `nm01`, `pb01`, `na02` e `cc38`. I casi tolti restano nella storia del repository.
  Un caso nuovo va aggiunto quando esegue codice nuovo o fissa una regola, non per ripetere con altri numeri un calcolo già provato.
  Le note che seguono raccontano i gruppi di casi versione per versione: alcuni dei casi che citano o descrivono (`cc01`, `cc39`, `cc40`, `cc42`, `co10`,
  `np01`, `np02`, `pm02`, `pm14`, `ts01`, `ts04`, `ut01`) sono tra quelli tolti.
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
  Dalla 0.2.60 in Guasto a terra MT l'esito è una riga di verifica (cambiano i casi con quel modulo: gli `mt`, `cc26` e `co05`)
  e la tensione di contatto ammissibile si può calcolare con la curva analitica al posto della tabella (campo nascosto `mt_fit`, Ctrl+clic sul grafico):
  caso `ut02`. Dalla stessa versione l'avviamento a gradini di più motori è verificato anche con la quota di intervento accumulata
  (somma, gradino per gradino, della durata divisa per il tempo di intervento a quella corrente; deve restare sotto il 100 %): nel caso `ma01` ogni
  gradino da solo passa, la somma no (119 %); nel caso `md01`, scritto prima, la verifica riporta in più la quota (39 %). Nei casi `co04` e `pb02`
  cambia solo il testo della selettività verso gli interruttori BT quando manca il guasto BT riportato al primario.
  Dalla 0.2.60, aprendo un file, i campi che il file non contiene tornano al valore di partenza (prima restavano quelli della pagina): un caso aperto
  dopo un altro dà gli stessi risultati di un caso aperto su una pagina nuova. Lo prova `prova.py --sporca`.
  Dalla 0.2.60 nei punti dentro un ramo di trasformatori in parallelo (fine del cavo del primario, morsetti secondari) il metodo scelto per il picco è
  applicato nel punto stesso (IEC 60909-0:2026, 8.1 e 8.2): con il metodo B il picco sul primario cresce del 15 % (prima era κ senza metodo), con il
  metodo C κ viene dalla frequenza equivalente calcolata nel punto (prima era riportato dal parallelo: scarti da −0,7 a +1,3 %). Cambiano i picchi dei
  punti di ramo nei casi `cc26`, `cc33`, `cc34`, `cc38`, `co13`, `ct01`, `lm02`, `ru01`, `ru02`, `ru03` e `ts02`; in `co11` solo
  l'ultima cifra nel foglio «Punti». Il caso `pr01` ha i rami del secondo stadio con R/X < 0,3 e a monte un parallelo di rami diversi con un ramo
  a R/X ≥ 0,3: con il metodo B il fattore 1,15 vale anche ai morsetti secondari.
  Dalla 0.2.60 con il tipo «Multipolare BT» (`tipo` o `ctype` = `mult`) e i campi di neutro e PE vuoti vale la sezione della formazione del cavo:
  uguale alla fase fino a 25 mm², l'anima ridotta da 35 mm² (35+25, 50+25, 70+35, 95+50, 120+70, 150+95, 185+95, 240+150, 300+150). Per gli altri
  cavi resta il minimo della CEI 64-8. Il caso `nm01` ha tre linee multipolari (150, 35 e 25 mm²) e il cavo al secondario 2 × 240. Nei casi
  `ru01`, `ru02`, `ru03` e `pr01`, con il cavo al secondario multipolare e il PE vuoto, i guasti monofase sono un po' più alti.
  Dalla 0.2.61 il guasto verso il conduttore di protezione si chiama «fase-PE» in tutti i risultati, nelle verifiche e nei fogli Excel (in alcuni
  punti era rimasto «fase-terra»), la sezione minima protetta senza cavo riporta il K accanto al valore e la nota di apertura dei file con la
  vecchia scheda «Guasto fase-terra» parla dei guasti fase-neutro e fase-PE: cambiano i nomi e i testi in 54 casi, nessun numero. Dalla stessa
  versione i coefficienti K dei cavi sono letti dalla tabella `CABLE_K` (prima erano scritti nel codice) e per l'alluminio valgono i valori della
  CEI 64-8, 434.3.2: 74 con PVC e 92 con EPR/XLPE, al posto di 76 e 94 della IEC 60364-4-43. Nei casi con cavi in alluminio (`co12`, `co14`, `co16`,
  `np04`) K²S² scende del 5,2 % (PVC) o del 4,2 % (EPR/XLPE) e la sezione minima protetta sale del 2,7 % o del 2,2 %; nessun esito cambia. La
  verifica del conduttore di protezione usa i K della Tabella 54C (76 e 94 con l'alluminio), come prima: in `co14` il PE da 50 mm² resta a 14,44 MA²s
  mentre il neutro passa a 13,69. Cambia l'impronta della tabella `CABLE_K` nella banca dati.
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
- `descrizioni.py` e `descrizioni.txt` — tutti i testi descrittivi dei tre programmi raccolti in un solo file, da rileggere e da
  cercare a ogni modifica (vedi «Le descrizioni» più sotto).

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

    python3 prove/prova.py                 confronto con il riferimento (circa un minuto)
    python3 prove/prova.py --excel         anche il ricalcolo dei fogli Excel
    python3 prove/prova.py altro.html      confronto di un altro file
    python3 prove/prova.py --solo cc,pm    solo i casi il cui nome inizia così
    python3 prove/prova.py --sporca        ogni caso aperto dopo altri otto casi molto diversi (circa 3 minuti)
    python3 prove/prova.py --aggiorna --excel    riscrive il riferimento

Servono Python con Playwright e Chromium; per `--excel` anche LibreOffice e openpyxl.

Il comando elenca i casi diversi con il valore di riferimento e quello attuale, e termina con 1 se cambiano
risultati o valori.

Con `--sporca` la pagina non è appena caricata: prima di ogni caso vengono aperti altri otto casi (`ut02`, `pb02`, `md01`, `ts03`, `co13`, `rp03`,
`rf02`, `np05`). Il confronto è lo stesso, con lo stesso riferimento: una differenza vuol dire che qualcosa è rimasto dal file aperto prima
(un campo, una levetta, un elenco). Va eseguito quando si aggiunge un campo o si tocca l'apertura dei file. Non si usa con `--aggiorna`.

## Le descrizioni

Quasi tutte le descrizioni di «Calcoli elettrici» sono nascoste finché non si preme «Descrizioni» o non si passa su una «i»: è facile
cambiare un calcolo, un campo o un nome e lasciare vecchia la frase che lo spiega. `descrizioni.py` le raccoglie tutte dal sorgente dei tre
programmi (paragrafi di descrizione, nuvolette delle «i», dei pulsanti e delle verifiche, descrizioni dei campi e dei moduli, note dei relè,
pagina «Norme e formule», descrizioni delle tabelle di «Gestione curve») e le scrive in `descrizioni.txt`. Non serve il browser.

    python3 prove/descrizioni.py                    riscrive prove/descrizioni.txt
    python3 prove/descrizioni.py --verifica         termina con 1 se il file non è aggiornato ed elenca le frasi cambiate
    python3 prove/descrizioni.py --cerca neutro PE  elenca le descrizioni che contengono tutte le parole

Regola: a ogni modifica di un calcolo, di un campo o di un nome si cercano qui le parole di ciò che è cambiato, si correggono le frasi nel
programma e si riscrive il file nella stessa modifica. Così le descrizioni cambiate si leggono nella differenza accanto al codice, e una
modifica di calcolo che non tocca nessuna descrizione si nota.

## Le nuvolette delle descrizioni

Dalla 0.2.26 ogni descrizione compare passando sul nome, in un'unica nuvoletta che il programma mette vicino al
nome. Le «i» restano nella pagina senza ingombro, per la tastiera: `fumetti.py` le mette a fuoco una per una e
misura dove finisce la nuvoletta, confrontando due immagini della pagina (prima e con la nuvoletta aperta). Segnala
quelle che non compaiono, quelle con un testo diverso da quello della «i», quelle che escono dalla finestra e
quelle che allargano la pagina.

    python3 prove/fumetti.py                                   larghezze abituali (da 320 a 1400 px)
    python3 prove/fumetti.py --largh 390                       solo una larghezza
    python3 prove/fumetti.py --caso prove/casi/cc26_....json   apre prima un caso, per avere più campi a video
    python3 prove/fumetti.py --salva /tmp/fumetti              salva l'immagine di quelli che non vanno

Servono Python con Playwright, Chromium e Pillow. Con un caso ricco di righe (trasformatori, cavi, motori) i
nuvolette controllate sono circa 150; senza, una decina in meno. Il comando termina con 1 se almeno una non va.

Va eseguito dopo le modifiche all'aspetto della pagina: `prova.py` non se ne accorge, perché confronta i risultati
e non la posizione delle nuvolette.

## Quando cambia qualcosa

Una differenza non è per forza un errore: può essere una correzione voluta. In quel caso si controlla che le
differenze siano solo quelle attese e si riscrive il riferimento con `--aggiorna --excel`, nella stessa modifica
che cambia il programma.
