# Sistema di Gestione delle Spese Personali
# Studente: Claudia Senzacqua
# Linguaggio: Python + SQLite

import sqlite3
conn = sqlite3.connect("spese.db")
cur = conn.cursor()

# Creiamo le tabelle
cur.execute("CREATE TABLE IF NOT EXISTS categorie(id INTEGER PRIMARY KEY, nome TEXT NOT NULL UNIQUE)")
cur.execute("CREATE TABLE IF NOT EXISTS spese(id INTEGER PRIMARY KEY, data TEXT NOT NULL, importo REAL NOT NULL CHECK(importo > 0), descrizione TEXT, categoria_id INTEGER NOT NULL, FOREIGN KEY(categoria_id) REFERENCES categorie(id))")
cur.execute("CREATE TABLE IF NOT EXISTS budget(id INTEGER PRIMARY KEY, mese TEXT NOT NULL, categoria_id INTEGER NOT NULL, limite REAL NOT NULL CHECK(limite > 0), FOREIGN KEY(categoria_id) REFERENCES categorie(id), UNIQUE(mese, categoria_id))")
conn.commit()
# 1. Gestione categorie
def gestione_categorie():
    nome = input("Nome della categoria: ")
    if nome == "":
        print("Errore: il nome non puo' essere vuoto.")
        return
    # Controlliamo se esiste gia'
    cur.execute("SELECT * FROM categorie WHERE nome = ?", (nome,))
    if cur.fetchone() is not None:
        print("La categoria esiste gia'.")
        return
    cur.execute("INSERT INTO categorie(nome) VALUES (?)", (nome,))
    conn.commit()
    print("Categoria inserita correttamente.")

    
# 2. Inserisci spesa
def inserisci_spesa():
    data = input("Data (YYYY-MM-DD): ")
    importo = float(input("Importo: "))
    categoria = input("Nome della categoria: ")
    descrizione = input("Descrizione: ")

    if importo <= 0:
        print("Errore: l'importo deve essere maggiore di 0.")
        return

    cur.execute("SELECT id FROM categorie WHERE nome = ?", (categoria,))
    riga = cur.fetchone()
    if riga is None:
        print("Errore: la categoria non esiste.")
        return

    categoria_id = riga[0]
    cur.execute("INSERT INTO spese(data, importo, descrizione, categoria_id) VALUES (?, ?, ?, ?)", (data, importo, descrizione, categoria_id))
    conn.commit()
    print("Spesa inserita correttamente.")



# 3. Definisci budget
def definisci_budget():
    mese = input("Mese (YYYY-MM): ")
    categoria = input("Nome della categoria: ")
    limite = float(input("Importo del budget: "))

    if limite <= 0:
        print("Errore: il budget deve essere maggiore di zero.")
        return

    cur.execute("SELECT id FROM categorie WHERE nome = ?", (categoria,))
    riga = cur.fetchone()
    if riga is None:
        print("Errore: la categoria non esiste.")
        return

    categoria_id = riga[0]
    # Se esiste gia' lo aggiorniamo, se no lo inseriamo
    cur.execute("SELECT id FROM budget WHERE mese = ? AND categoria_id = ?", (mese, categoria_id))
    if cur.fetchone() is not None:
        cur.execute("UPDATE budget SET limite = ? WHERE mese = ? AND categoria_id = ?", (limite, mese, categoria_id))
    else:
        cur.execute("INSERT INTO budget(mese, categoria_id, limite) VALUES (?, ?, ?)", (mese, categoria_id, limite))
    conn.commit()
    print("Budget mensile salvato correttamente.")

    

# 4. Report
def visualizza_report():
    print("1. Totale spese per categoria")
    print("2. Spese mensili vs budget")
    print("3. Elenco completo delle spese")
    scelta = input("Inserisci la tua scelta: ")

    if scelta == "1":
        cur.execute("SELECT c.nome, SUM(s.importo) FROM spese s JOIN categorie c ON c.id = s.categoria_id GROUP BY c.nome")
        print("Categoria - Totale Speso")
        for nome, totale in cur.fetchall():
            print(nome, "-", totale)

    elif scelta == "2":
        mese = input("Mese (YYYY-MM): ")
        cur.execute("SELECT c.nome, SUM(s.importo), b.limite FROM spese s JOIN categorie c ON c.id = s.categoria_id LEFT JOIN budget b ON b.categoria_id = c.id AND b.mese = ? WHERE substr(s.data, 1, 7) = ? GROUP BY c.nome", (mese, mese))
        for nome, speso, limite in cur.fetchall():
            print("Categoria:", nome)
            print("Speso:", speso)
            if limite is None:
                print("Budget: non definito")
                print("Stato: NESSUN BUDGET DEFINITO")
            else:
                print("Budget:", limite)
                if speso > limite:
                    print("Stato: SUPERAMENTO BUDGET")
                else:
                    print("Stato: BUDGET RISPETTATO")

    elif scelta == "3":
        cur.execute("SELECT s.data, c.nome, s.importo, s.descrizione FROM spese s JOIN categorie c ON c.id = s.categoria_id ORDER BY s.data")
        print("Data - Categoria - Importo - Descrizione")
        for data, nome, importo, descrizione in cur.fetchall():
            print(data, "-", nome, "-", importo, "-", descrizione)
    else:
        print("Scelta non valida.")

# Menu principale
print("Benvenuto nel SISTEMA SPESE PERSONALI")

while True:
    print("-------------------------")
    print("SISTEMA SPESE PERSONALI")
    print("-------------------------")
    print("1. Gestione Categorie")
    print("2. Inserisci Spesa")
    print("3. Definisci Budget Mensile")
    print("4. Visualizza Report")
    print("5. Esci")
    print("-------------------------")

    scelta = input("Inserisci la tua scelta: ")

    if scelta == "1":
        gestione_categorie()
    elif scelta == "2":
        inserisci_spesa()
    elif scelta == "3":
        definisci_budget()
    elif scelta == "4":
        visualizza_report()
    elif scelta == "5":
        print("Uscita...")
        break
    else:
        print("Scelta non valida. Riprovare.")

conn.close()
