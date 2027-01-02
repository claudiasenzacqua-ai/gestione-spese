PRAGMA foreign_keys = ON;

CREATE TABLE categorie (
    id INTEGER PRIMARY KEY,
    nome TEXT NOT NULL UNIQUE
);

CREATE TABLE spese (
    id INTEGER PRIMARY KEY,
    data TEXT NOT NULL,
    importo REAL NOT NULL CHECK(importo > 0),
    descrizione TEXT,
    categoria_id INTEGER NOT NULL,
    FOREIGN KEY (categoria_id) REFERENCES categorie(id)
);

CREATE TABLE budget (
    id INTEGER PRIMARY KEY,
    mese TEXT NOT NULL,
    categoria_id INTEGER NOT NULL,
    limite REAL NOT NULL CHECK(limite > 0),
    UNIQUE(mese, categoria_id),
    FOREIGN KEY (categoria_id) REFERENCES categorie(id)
);
INSERT INTO categorie (nome) VALUES ('Alimentari');
INSERT INTO categorie (nome) VALUES ('Trasporti');

INSERT INTO spese (data, importo, descrizione, categoria_id)
VALUES ('2027-01-02', 50.00, 'Spesa', 1);

INSERT INTO spese (data, importo, descrizione, categoria_id)
VALUES ('2027-01-02', 15.00, 'Biglietto autobus', 2);

INSERT INTO budget (mese, categoria_id, limite)
VALUES ('2027-01', 1, 200.00);

INSERT INTO budget (mese, categoria_id, limite)
VALUES ('2027-01', 2, 100.00);

SELECT c.nome, SUM(s.importo) AS totale
FROM spese s
JOIN categorie c ON s.categoria_id = c.id
GROUP BY c.nome;
