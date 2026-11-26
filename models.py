import psycopg2

class Prodotto:
    def __init__(self, id_prodotto, codice, nome, prezzo, scorta_minima, giacenza):
        self.id = id_prodotto
        self.codice = codice
        self.nome = nome
        self.prezzo = prezzo
        self.scorta_minima = scorta_minima
        self.giacenza = giacenza

    def is_sottoscorta(self):
        return self.giacenza < self.scorta_minima

    def registra_movimento(self, conn, tipo, quantita):
        if quantita <= 0:
            print("[ERRORE] La quantità deve essere maggiore di zero.")
            return False

        if tipo == "SCARICO" and self.giacenza < quantita:
            print(f"[ERRORE] Giacenza insufficiente per {self.codice}: "
                  f"richiesti {quantita}, disponibili {self.giacenza}.")
            return False

        with conn:
            with conn.cursor() as cur:
                cur.execute(
                    "INSERT INTO movimenti_magazzino (prodotto_id, tipo, quantita) VALUES (%s, %s, %s)",
                    (self.id, tipo, quantita)
                )

        self.giacenza += quantita if tipo == "CARICO" else -quantita
        print(f"[OK] {tipo} di {quantita} pz registrato su {self.codice}. Nuova giacenza: {self.giacenza}")
        return True


def carica_catalogo(conn):
    query = """
        SELECT
            p.id,
            p.codice,
            p.nome,
            p.prezzo,
            p.scorta_minima,
            COALESCE(SUM(
                CASE
                    WHEN m.tipo = 'CARICO' THEN m.quantita
                    WHEN m.tipo = 'SCARICO' THEN -m.quantita
                    ELSE 0
                END
            ), 0) AS giacenza_attuale
        FROM prodotti p
        LEFT JOIN movimenti_magazzino m ON p.id = m.prodotto_id
        GROUP BY p.id, p.codice, p.nome, p.prezzo, p.scorta_minima
        ORDER BY p.codice;
    """
    catalogo = {}
    with conn.cursor() as cur:
        cur.execute(query)
        for riga in cur.fetchall():
            prodotto = Prodotto(*riga)
            catalogo[prodotto.codice] = prodotto
    return catalogo


def leggi_ultimi_movimenti(conn, limite=10):
    query = """
        SELECT m.data_movimento, p.codice, p.nome, m.tipo, m.quantita
        FROM movimenti_magazzino m
        INNER JOIN prodotti p ON m.prodotto_id = p.id
        ORDER BY m.data_movimento DESC
        LIMIT %s;
    """
    with conn.cursor() as cur:
        cur.execute(query, (limite,))
        return cur.fetchall()
    
def aggiungi_prodotto(conn, codice, nome, prezzo, scorta_minima):
    if prezzo < 0:
        print("ERRORE, il prezzo non puó essere negativo")
        return False
    elif scorta_minima < 0:
        print("ERRORE, la scorta deve essere maggiore di 0")
        return False
    #indispensabile per mandare comandi ad SQL per leggere i risultati abbiamo bisogno di un cursore
    
    try:
        with conn:
            with conn.cursor() as cur:
            #qui ordiniamo al cursore di eseguire il comando SQL
                cur.execute(
                
                "INSERT INTO prodotti(codice, nome, prezzo, scorta_minima) VALUES(%s, %s, %s, %s)", 
                (codice, nome, prezzo, scorta_minima) 
                
                )
        
            print(f"[OK] Prodotto {codice} aggiunto al catalogo.")
            return True
                
    except:
        print(f"[ERRORE] esiste gia un prodotto con il codice: {codice} ")
            
 
       

        
    