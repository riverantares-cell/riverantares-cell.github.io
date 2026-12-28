Mathematical Materiality 2.27 — dipendenze dei replay del deposito
Data contenuti: 8 settembre 2026 (programma osservativo invariato dalla 2.23).

Ambiente gia' collaudato per la capsula e usato per il kit:
Python 3.13.13 (codice di confezionamento e hash: Python >=3.11)
NumPy 2.4.6
SciPy 1.18.0
SymPy 1.14.0
mpmath 1.3.0

Comandi, dalla cartella DA_CARICARE:
  python -B verifica_deposito_227.py --archivi
  python -B verifica_deposito_227.py --replay
  python -B audit_programma_220.py
  python -B verifica_deposito_227.py --descrittore    (ottavo archivio, 2.25: NumPy, SymPy; pochi secondi)
  python -B verifica_deposito_227.py --programma   (nono archivio, 2.27: NumPy, SciPy, SymPy, Matplotlib; circa 13 minuti)

Il primo usa soltanto la libreria standard. Il collaudo 2.23 estrae l'archivio della cella in una
copia temporanea, imposta MM_SPARC_DIR sui dati SPARC inclusi e rilancia i calcoli semi-analitici
(NGC 5055, scansione SPARC ridotta, floor UV, quadrupolo lisciato) confrontandoli con i valori attesi.
Il replay P2/P9 richiede NumPy, SciPy, SymPy e mpmath.
L'audit limitato P5/P7 usa la libreria standard; il test P6 usa NumPy;
i due test P8 usano la libreria standard. Nessun nuovo fit o spettro CAMB.

Installazione in un ambiente dedicato (non viene eseguita dal pacchetto):
  python -m pip install -r requirements_replay.txt

Il replay estrae una copia temporanea e non modifica il deposito o i dati
originari. Serve spazio temporaneo aggiuntivo: l'archivio P2/P9 va estratto
integralmente. Il primo avvio su disco freddo puo' richiedere diversi minuti.

Non necessari ai comandi sopra: GPU, Numba, CAMB compilato, toolchain WSL,
cataloghi esterni aggiuntivi o accesso di rete durante i controlli.
Matplotlib 3.11.1 e' la versione della figura originale; serve al solo collaudo --programma (tre figure rigenerate).

Per nuove simulazioni/fit: vedere i produttori originali e i requisiti
specifici; non sono tutti resi portabili dal presente kit. Il modulo CAMB
richiede compilazione e dipendenze proprie, non incluse nell'ambiente replay.
Gli archivi contengono sorgenti e dati selezionati, non runtime binari.

Il collaudo --descrittore estrae l'ottavo archivio ed esegue verifica_descrittore_p11.py: riverifica l'algebra e la topologia delle Fasi 1-5 (autovalori di catena, identita' di Koide, sistema delle cariche dei quark), non un confronto con dati osservativi.

Il collaudo --programma estrae il nono archivio ed esegue esegui_tutto.py (script A-K): riverifica i 61 controlli del cantiere 2.27 — decomposizione di Hodge del flusso, aggiornamento ritardato in aritmetica razionale esatta, lemma di elicita', difetto e cella, onda su reticolo 2+1, covarianza alpha = beta, massa nulla, reticolo cubico 3+1, azione di placchetta con Noether discreto, legge angolare esatta — senza dati esterni; le tre figure vengono rigenerate nella copia temporanea, il deposito non viene toccato.
