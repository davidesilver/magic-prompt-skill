# Optional advanced workflows

Optional reference for complex tasks. The core skill decides if and when these examples apply. Capabilities and tools below are replaceable; never assume a provider is present or authorized.

## Esempi di guardrail

- Modello ed effort della sessione restano quelli in uso. Niente cambi a meta' lavoro.
- Dimensionamento del modello a inizio sessione: classifica il lavoro per peso e rischio (meccanico / ordinario / difficile / critico, in linea con la tabella di routing) e dichiara in una riga il modello consigliato: il piu' potente dove rischio o complessita' lo richiedono, altrove il piu' leggero che regge quel rischio.
- Se il runtime non lascia scegliere il modello all'agente, dillo e registra il consiglio per l'utente: niente finzione.
- Leggere questo file non equivale a eseguirlo. Ogni passaggio dichiarato completato richiede un artefatto o un comando/prova nel Registro.
- Le soglie di contesto (50%/60%) richiedono telemetria reale. Se il runtime non la espone, dichiaralo e applica solo azioni che il coordinatore puo' eseguire (es. `handoff` a fine task o a contesto lungo).
- Verifica hook e strumenti attivi nel runtime. Se assenti: "non disponibile", niente finzione.
- Nessuna interfaccia grafica senza schizzo ASCII approvato.
- Approvazioni gia' espresse dall'utente nel messaggio valgono: non richiederle.

## Preflight opzionale

Verifica la disponibilità nel runtime. Il [protocollo di discovery](skill-discovery.md) copre gli strumenti mancanti.

## Routing per task

Scegli il percorso piu' corto che regge il rischio, dichiaralo in una riga.

| Task | Percorso |
|---|---|
| Piccolo intervento, bug limitato, modifica documentale | Diretto. `diagnosing-bugs` se bug. Nessun council. |
| Requisiti ambigui | `brainstorming` + `/wayfinder` + `/grill-me` (una domanda alla volta, con risposta consigliata). |
| Decisione architetturale significativa | `/llm-council` sulla decisione. |
| Decisione commerciale concreta (prezzo, offerta, posizionamento) | `/roast-room`, modalita' scelta per reversibilita' e costo; leggere roster e brain. |
| Due decisioni distinte, una tecnica e una commerciale | Entrambi i council, uno per decisione. |

Classifica a voce: Spike, Bounded o Architectural. Principio anti-rifacimento: prima di progettare da zero verifica cio' che esiste gia' nel repo (`ponytail`), in `awesome-llm-apps` per app LLM, o tramite `/skill-compass`. Se esiste un brief strategico autorizzato, verifica che l'iniziativa serva le priorità.

## Gate (proporzionati)

- **Gate 1**: Destinazione, scope e mappa decisioni, per lavori non banali. Niente council o codice prima del via.
- **Gate 2**: sintesi del council (accordi, scontri, punti ciechi). Solo se un council e' stato convocato.
- **Gate 3**: `intent.md` e batteria di test TDD proposta, prima di toccare codice di produzione.

Task piccoli: un solo gate o nessuno, se l'utente ha gia' dato l'ok.

## Governance

`intent.md` in radice: requisiti verbatim, vincoli non negoziabili, fuori scope, criteri di accettazione misurabili.

Checklist spec adattiva (estende `intent.md`, non e' una fase ne' un set fisso di documenti): per un'app completa copri PRD (cosa fa e per chi), TRD (da quali componenti e' fatta), flusso app (ogni schermata, ogni click), design brief, schema backend e piano incrementale. Per una modifica piccola solo gli aspetti che tocca. Aggiorna `CLAUDE.md`/`AGENTS.md` (issue tracker, glossario, ADR) con `/claude-code-setup` o i metodi Pocock disponibili, verificando i nomi reali delle skill nel runtime.
Per scrivere intent.md, CLAUDE.md/AGENTS.md e istruzioni destinate ad agenti o persone: [istruzioni-chiare.md](istruzioni-chiare.md) (principi di chiarezza, prompt di riscrittura e verifica obbligatoria prima dell'uso). Non per testi legali o di marketing.


## Implementazione

1. Isolamento branch quando serve: `wt switch -c "$BRANCH"` solo se `worktrunk` e' installato (su Windows `WindowsApps\wt.EXE` e' Windows Terminal, non `worktrunk`), altrimenti `git worktree add "../$BRANCH" -b "$BRANCH" <base-branch>`. Template `templates/wt.toml` opzionale.
2. `/implement` con deep modules (interfaccia semplice, interno robusto) e TDD proporzionato al rischio: Red, Green, Refactor. Dynamic-First, Coordinate-Fallback solo per UI/automazione.
3. 3 fallimenti sullo stesso errore: stop e `diagnosing-bugs`, non altri giri.
4. Toolchain: conserva quella esistente. Rsbuild/Rslib/Rspress/Rsdoctor solo per un bisogno tecnico dimostrato (progetto nuovo senza bundler, libreria da pubblicare, regressione di bundle misurata). Nessuna promessa di startup o HMR: si misura.
5. Verifica nativa del repository: individua ed esegui build, typecheck e test suite locali (`pytest`, `npm test`, `cargo test`, ecc.). Solo per UI web con smoke test visivo, usa lo strumento browser nativo dell'host (su Antigravity il subagent `browser`, altrove Playwright/CLI locale); non delegare build o smoke test a meta-router esterni.
6. Review indipendente `/claudex-loop` contro ogni criterio di `intent.md`, con ruoli per costo (sezione sotto): costruisce il livello piu' economico che regge il rischio, ispeziona Claude in sessione nuova. Mai lo stesso agente come builder e ispettore.
7. Pulizia testi pre-commit/PR: applica `unslop` (se disponibile) su commit message, PR e documentazione modificata.

## Ruoli per costo (builder economico, revisore capace)

Principio: il revisore e' il modello piu' capace, il builder il piu' economico che regge il rischio. Costo e capacita' si verificano nel runtime, non si assumono.

| Livello | Lavoro | Builder | Ispettore (sessione nuova) |
|---|---|---|---|
| 0 | Decisioni meccaniche: classificare, instradare, scegliere tra opzioni con criteri espliciti | Modello locale se presente | Il coordinatore ricontrolla la scelta; nessuna approvazione delegata |
| 1 | Semplice o ripetitivo: fixture, rename, doc, estrazione, helper isolato con test | Antigravity (`agy`, `builder=antigravity`) | Codex se il rischio e' basso, altrimenti Claude |
| 2 | Implementazione ordinaria con criteri e prove chiari | Codex (`builder=codex`) | Claude (con `builder=codex` l'ispettore di claudex-loop e' gia' Claude) |
| 3 | Architettura, sicurezza, soldi, migrazioni, lavoro ambiguo o irreversibile | Claude | Codex o Antigravity in sessione nuova, piu' prove del coordinatore |

- Modelli locali: prima di assegnare il livello 0 elenca cio' che c'e' (`lms ls`, `ollama list`; `doctor.py` segnala solo se le CLI esistono). Se non ce n'e', il livello 0 passa al livello 1. Il modello locale non decide su rischio alto o azioni irreversibili e non approva review: propone, il coordinatore verifica.
- Passa `builder=codex|antigravity` a `/claudex-loop`. Le revisioni del piano restano al peer provider della skill (cambiare chi pianifica richiede di aprire la conversazione nell'altro host).
- Se un livello non e' disponibile (CLI assente, quota esaurita, modello locale non avviato): dichiaralo e sali di un livello, senza finzione e senza cambiare modello a meta' sessione.
- Il Registro prove riporta per ogni passaggio builder e ispettore effettivi (modello richiesto e osservato).

## Registro prove (obbligatorio)

Una riga per passaggio, in `kickoff-log.md` del progetto o nel messaggio finale:

`skill | percorso risolto | motivo | stato (eseguita / saltata + motivo / bloccata) | artefatto | comando o prova`

Nessun passaggio "completato" senza prova. Per enforcement rigido serve un runner che valida lo stato, non Markdown.

## Chiusura

Riepilogo diff, risultati dei comandi di prova, ticket wayfinder chiusi, pulizia worktree effimeri (`wt remove` o `git worktree remove`). Poi `/handoff` se il contesto e' lungo.
