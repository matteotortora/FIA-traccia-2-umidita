# Traccia 2 - Classificazione delle misurazioni di umidità

Scrivere un programma Python per l'analisi dei dati di monitoraggio ambientale.

Il file di input è un CSV contenente misurazioni giornaliere relative a diverse stazioni di monitoraggio ambientale. I dati sono sintetici.

Ciascuna riga contiene le seguenti informazioni:

| Campo | Descrizione |
|---|---|
| `date` | Data (`YYYY-MM-DD`) |
| `station` | Identificativo della stazione |
| `temperature` | Temperatura (°C), una cifra decimale |
| `humidity` | Umidità relativa (%), intero |
| `pm10` | Concentrazione di PM10 (µg/m³), intero |
| `rainfall` | Precipitazioni giornaliere (mm), una cifra decimale |

Per ogni coppia stazione-data è presente una sola misurazione. Non vi sono dati mancanti. Nella cartella `data` sono disponibili tre file di test, con rispettivamente 15, 300 e 36.500 misurazioni (intestazione esclusa).

## Elaborazioni richieste

Classificare le misurazioni di umidità in tre categorie:

- Bassa: umidità inferiore al 40%.
- Media: umidità compresa tra il 40% e il 70%, estremi inclusi.
- Alta: umidità superiore al 70%.

Per ciascuna stazione calcolare:

1. Il numero di misurazioni appartenenti a ciascuna categoria.
2. La percentuale di misurazioni appartenenti a ciascuna categoria (rispetto al totale delle misurazioni della stazione).

Individuare inoltre la stazione con la maggiore percentuale di misurazioni nella categoria alta.

## Interfaccia utente

Il programma deve:

- Richiedere il percorso del file di input e leggere i dati.
- Consentire di specificare una data iniziale e una data finale (formato `YYYY-MM-DD`). Entrambi gli estremi sono inclusi. Se una data non viene specificata, non applicare il relativo limite; se entrambe sono omesse, analizzare tutti i dati.
- Visualizzare a terminale le statistiche e il risultato globale richiesto dalla traccia.
- Richiedere il percorso del file di output e salvare le statistiche in formato CSV, con intestazione e una riga per stazione. Il risultato globale deve essere visualizzato a terminale e non va inserito nel CSV.

Se non vi sono misurazioni nell'intervallo selezionato, segnalarlo e terminare senza errori, senza scrivere il file di output. Si assumano input validi (compresi i percorsi e le date specificate). In caso di parità tra stazioni, scegliere quella con identificativo alfabeticamente precedente. Riportare i valori decimali con due cifre decimali in output; non arrotondare le statistiche intermedie. I risultati possono essere riportati in qualsiasi ordine.

## Linee guida per lo svolgimento

- Uno studente sviluppa l'interfaccia utente (`main.py`), inclusa la lettura, la selezione dei dati e la scrittura dei risultati. L'altro sviluppa le funzioni di elaborazione (`analysis.py`). Quest'ultimo modulo non deve interagire con l'utente né leggere o scrivere file.
- Prima di iniziare, concordare le funzioni, i parametri, le strutture dati e i valori restituiti. Riportare brevemente l'interfaccia concordata nel README del fork (un solo studente si occupi della modifica).
- Utilizzare esclusivamente Python e la sua libreria standard. Non è consentito utilizzare NumPy, Pandas, Matplotlib o altre librerie esterne.
- Effettuare un fork per coppia, aggiungere il secondo studente come collaboratore e clonare il fork su entrambi i computer. Sviluppare su due branch distinti, `interface` e `computation`, effettuando commit e push progressivi da parte di entrambi.
- Verificare separatamente le due componenti, anche con semplici dati di prova. Integrare i branch in `main`, verificare il programma completo e fare il push di `main`.
- Al termine delle due ore, aprire una pull request dal `main` del fork verso il `main` del repository del docente. Non effettuare il merge della pull request. Non modificare il branch consegnato dopo la scadenza.

È preferibile consegnare un programma eseguibile che implementa solo parte delle funzionalità richieste, piuttosto che un programma completo ma non funzionante.

## Esempio di risultato

Analizzando l’intero file `data/test_small.csv`, il file di output deve contenere le seguenti informazioni (l’ordine delle righe non è vincolante):

```csv
station,n_low,n_medium,n_high,pct_low,pct_medium,pct_high
S01,1,3,1,20.00,60.00,20.00
S02,0,2,3,0.00,40.00,60.00
S03,2,2,1,40.00,40.00,20.00
```

Risultato globale a terminale: **Stazione con maggiore percentuale di umidità alta: S02**.

## Estensione facoltativa

Individuare la categoria più frequente per ciascuna stazione. In caso di parità, riportare tutte le categorie a pari merito.


## Interfaccia concordata

### Studente A – main.py (branch interface)

- `read_csv(path)`: legge il file CSV e restituisce una lista di dizionari.
- `filter_dates(data, start, end)`: filtra i dati per data, con estremi inclusi e limiti facoltativi. Restituisce una lista di dizionari contenenti station e humidity, quest'ultima di tipo intero.
- `save_csv(path, results)`: salva le statistiche nel file CSV di output.

### Studente B – analysis.py (branch computation)

- `classify_humidity(humidity)`: riceve un valore intero di umidità e restituisce una stringa: low, medium oppure high.
- `calculate_statistics(data)`: riceve la lista delle misurazioni filtrate e restituisce una lista di dizionari contenenti le statistiche per stazione.
- `find_max_high(results)`: riceve le statistiche e restituisce l'identificativo della stazione con maggiore percentuale di umidità alta. In caso di parità, restituisce la stazione alfabeticamente precedente.

### Strutture dati condivise

Dati in ingresso:
- station: stringa
- humidity: intero

Risultati:
- station: stringa
- n_low: intero
- n_medium: intero
- n_high: intero
- pct_low: float
- pct_medium: float
- pct_high: float
