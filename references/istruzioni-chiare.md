# Istruzioni che non si fraintendono (principi ASD-STE100 adattati)

Principi per scrivere istruzioni che chi legge, persona o agente, non puo' fraintendere. Derivano da ASD-STE100, l'inglese tecnico semplificato dei manuali di manutenzione aerea (53 regole, circa 900 parole approvate; Issue 9, gennaio 2025; PDF gratuito su asd-ste100.org). Ripresi da un post X di Andrej Karpathy (2 ottobre 2026) e dalla guida in spagnolo di Javi Gil (21 novembre 2026), qui tradotti e adattati all'italiano.

Non e' la norma ufficiale ne' conformita' certificabile: in italiano si applicano solo i principi. Nessuno studio misura se migliori le risposte dell'IA; i test pubblicati dal creatore sono osservazioni singole su un modello. Mai dichiarare un testo "conforme ASD-STE100": il nome e' marchio dell'associazione ASD, che non certifica prodotti di terzi.

## Quando usarla

- Istruzioni che qualcuno deve seguire passo passo: intent.md, CLAUDE.md/AGENTS.md, procedure aziendali, manuali, istruzioni per un assistente IA.

## Quando no

- Testi che devono suonare come chi li scrive: marketing, vendite, messaggi delicati. La norma stessa non e' pensata per la scrittura generale.
- Contratti e testi legali: riscrivere cambia le sfumature, e li' le sfumature sono il testo. Nei documenti di conformita' (es. PPWR/EUDR) usarla solo con la clausola "mantieni ogni dato, condizione e riserva" e ricontrollare riga per riga.
- Al 100%: la norma intera e' troppo rigida. Karpathy stesso la ammorbidisce chiedendo "80% of the way".

## I sette principi (adattati all'italiano)

1. La stessa parola per la stessa cosa. Se una cosa ha due nomi, sceglierne uno e usarlo sempre.
2. La parola semplice. Parole di tutti i giorni al posto di quelle ricercate ("fai", non "procedi a effettuare").
3. Frasi corte. Circa 20 parole al massimo in un'istruzione, 25 in una spiegazione, sei frasi per paragrafo. Corto non vuol dire telegrafico: non togliere gli articoli.
4. Un'istruzione per frase. Con piu' passi: lista numerata nell'ordine in cui si eseguono.
5. Ordini diretti e voce attiva. "Invia la fattura", non "la fattura dovra' essere inviata". Se il compito e' di un altro, dire chi lo fa.
6. La condizione, prima. "Se succede questo, fai questo", non il contrario.
7. I termini tecnici restano. Nomi di prodotti, programmi e termini di mestiere non si semplificano: si scrivono sempre uguali.

## Prompt di riscrittura (versione completa)

Da usare per i testi che andranno a persone o agenti. Riempire le parti in maiuscolo.

```
Ti incollo un testo con istruzioni. Lo leggera' [CHI LO LEGGE: UN DIPENDENTE NUOVO, UN CLIENTE, IL MIO TEAM O UN ASSISTENTE IA].

Riscrivilo in italiano con queste sette regole. Vengono dalla norma con cui si scrivono i manuali di manutenzione degli aerei (ASD-STE100). Applicala all'80%: se una regola rende una frase innaturale, saltala in quella frase.

1. La stessa parola per la stessa cosa. Se il testo chiama una cosa in due modi, scegline uno e usalo fino alla fine.
2. La parola semplice. Sostituisci le parole ricercate con quelle di tutti i giorni.
3. Frasi corte. Al massimo 20 parole in un'istruzione e 25 in una spiegazione.
4. Un'istruzione per frase. Se ci sono piu' passi, fai una lista numerata nell'ordine in cui si eseguono.
5. Ordini diretti e in voce attiva. Scrivi "invia la fattura", non "la fattura deve essere inviata". Quando il compito e' di un'altra persona, di' chi lo fa.
6. La condizione, prima. Scrivi "se succede questo, fai questo", non il contrario.
7. I miei termini tecnici non si toccano. Lasciali cosi' come sono: [NOMI DI PRODOTTI, PROGRAMMI E TERMINI].

E tre limiti:
- Non cambiare nessun dato. Cifre, scadenze, prezzi, nomi e condizioni restano identici.
- Non aggiungere passi, consigli o dati che non sono nel mio testo.
- Se qualcosa non e' chiaro o manca un dato, non inventarlo. Lascialo com'e' e segnalalo alla fine in una lista chiamata "Dubbi".

Alla fine, dimmi quali parole hai unificato: quale hai tenuto e quali hai tolto.

Ecco il testo:

[INCOLLA QUI IL TESTO]
```

Versione corta, da mettere in coda al testo: `Riscrivi questo testo. Rispondi all'80% di ASD-STE100.`

## Verifica prima dell'uso (sempre)

1. Dati uno a uno: cifre, scadenze, prezzi, nomi e condizioni contro l'originale. Piu' corto puo' voler dire meno completo: nel test del creatore la versione semplificata aveva perso un'istruzione di sicurezza.
2. Lista dei dubbi: rispondere e far rigenerare il testo.
3. Parole unificate: controllare la scelta fatta e cercare quella sfuggita.
4. Prova reale: far eseguire le istruzioni a chi non conosce il compito, senza aiutarlo; dove si ferma, manca qualcosa. Per un agente: provare su circa 5 casi reali prima di lasciarlo solo.

## Fonti

- Guida di Javi Gil (spagnolo, 21 nov 2026): https://www.javiggil.com/2aecd05a20c5
- Post X di Andrej Karpathy (2 ott 2026): https://x.com/karpathy/status/2105819303471976479
- Norma ASD-STE100: https://asd-ste100.org (Issue 9, gennaio 2025; gratuita, copyright ASD)

Aggiunta il 28 nov 2026 su indicazione di Davide ("vedi tu cosa farne... se lo ritieni puoi anche aggiornare la mia skill magic", WhatsApp 28 nov 2026, 23:52).
