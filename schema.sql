CREATE TABLE prodotti (
    id SERIAL PRIMARY KEY,
    codice VARCHAR(20) UNIQUE NOT NULL,
    nome VARCHAR(100) NOT NULL,
    prezzo NUMERIC(10, 2) NOT NULL,
    scorta_minima INT NOT NULL DEFAULT 5
);

CREATE TABLE movimenti_magazzino (
    id SERIAL PRIMARY KEY,
    prodotto_id INT NOT NULL REFERENCES prodotti(id),
    tipo VARCHAR(10) NOT NULL CHECK (tipo IN ('CARICO', 'SCARICO')),
    quantita INT NOT NULL CHECK (quantita > 0),
    data_movimento TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

INSERT INTO prodotti (codice, nome, prezzo, scorta_minima) VALUES
('ART-001', 'Cuscinetto a sfera SKF', 18.50, 10),
('ART-002', 'Valvola pneumatica 1/2', 42.00, 5),
('ART-003', 'Sensore induttivo M12', 29.90, 8);

INSERT INTO movimenti_magazzino (prodotto_id, tipo, quantita) VALUES
(1, 'CARICO', 15),
(2, 'CARICO', 6),
(3, 'CARICO', 4);