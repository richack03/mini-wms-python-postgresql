import psycopg2
from config import DB_CONFIG
from models import carica_catalogo, leggi_ultimi_movimenti
from models import aggiungi_prodotto


def mostra_catalogo(catalogo):
    print("\n--- GIACENZE DI MAGAZZINO ---")
    for p in catalogo.values():
        stato = " [!] SOTTOSCORTA" if p.is_sottoscorta() else ""
        print(f"{p.codice} | {p.nome:<25} | Prezzo: {p.prezzo:>6} EUR | "
              f"Giacenza: {p.giacenza:>3} pz (Min: {p.scorta_minima}){stato}")


def esegui_movimento(conn, catalogo, tipo):
    codice = input(f"Inserisci codice articolo per {tipo} (es. ART-001): ").strip().upper()
    if codice not in catalogo:
        print("[ERRORE] Codice articolo non trovato.")
        return

    try:
        quantita = int(input("Inserisci quantità: "))
    except ValueError:
        print("[ERRORE] Inserisci un numero intero valido.")
        return

    prodotto = catalogo[codice]
    if prodotto.registra_movimento(conn, tipo, quantita) and prodotto.is_sottoscorta():
        da_ordinare = prodotto.scorta_minima - prodotto.giacenza
        print(f"  [ALERT] Scorta minima violata! Approvvigionare almeno {da_ordinare} pz.")

def nuovo_prodotto(conn):
    codice = input("Inserisci il codice del prodotto (es ART-001): ").strip().upper()
    nome = input("Inserisci nome prodotto: ").strip().upper()
    while True:
        try:
            prezzo = float(input("Inserisci prezzo: "))
        except ValueError:
            print("[ERRORE] Inserisci un numero decimale")
        
        break
       
    while True: 
        try:
            scorta_minima = int(input("inserisci scorta: "))
        except ValueError:
            print("[ERRORE] inserisci un valore numerico")
            
        break
         
    aggiungi_prodotto(conn, codice, nome, prezzo, scorta_minima)



def main():
    conn = psycopg2.connect(**DB_CONFIG)
    try:
        while True:
            catalogo = carica_catalogo(conn)
            print("\n=== MINI-WMS (Python + PostgreSQL) ===")
            print("1. Visualizza giacenze e alert sottoscorta")
            print("2. Registra CARICO merce (da fornitore)")
            print("3. Registra SCARICO merce (ordine cliente)")
            print("4. Ultimi 10 movimenti di magazzino")
            print("5. Aggiungi nuovo prodotto a catalogo")
            print("0. Esci")

            scelta = input("Scegli un'opzione: ").strip()

            if scelta == "1":
                mostra_catalogo(catalogo)
            elif scelta == "2":
                esegui_movimento(conn, catalogo, "CARICO")
            elif scelta == "3":
                esegui_movimento(conn, catalogo, "SCARICO")
            elif scelta == "4":
                print("\n--- ULTIMI MOVIMENTI ---")
                for data, codice, nome, tipo, qta in leggi_ultimi_movimenti(conn):
                    print(f"{data.strftime('%Y-%m-%d %H:%M')} | {tipo:<7} | {codice} ({nome}) | {qta} pz")
            elif scelta == "5":
                nuovo_prodotto(conn)
            elif scelta == "0":
                print("Chiusura programma.")
                break
            else:
                print("Scelta non valida.")
    finally:
        conn.close()


if __name__ == "__main__":
    main()