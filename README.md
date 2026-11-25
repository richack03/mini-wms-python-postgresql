# Mini-WMS Magazzino (Python + PostgreSQL)

Prototipo gestionale per il controllo delle giacenze, dei movimenti di carico/scarico e degli alert di riordino sottoscorta, ispirato ai flussi logici dei moduli Inventory degli ERP moderni (come Odoo).

## Architettura e Scelte Tecniche
* **Database Relazionale (PostgreSQL):** separazione tra anagrafica (`prodotti`) e log transazionale (`movimenti_magazzino`) collegati tramite chiave esterna, con calcolo dinamico della giacenza tramite `LEFT JOIN`, `CASE WHEN` e `GROUP BY`.
* **Programmazione ad Oggetti (Python):** mappatura dei record estratti dal database nella classe `Prodotto`, con incapsulamento delle regole di validazione e controllo scorta minima.
* **Sicurezza:** utilizzo di query parametrizzate (`psycopg2`) per prevenire SQL Injection e gestione separata delle credenziali tramite `.gitignore`.

## Come avviarlo in locale
1. Creare il database `magazzino_odoo_demo` su PostgreSQL ed eseguire lo script `schema.sql`.
2. Installare le dipendenze: `pip install -r requirements.txt`
3. Copiare `config.example.py` in `config.py` e inserire le proprie credenziali PostgreSQL.
4. Avviare l'applicazione: `python main.py`