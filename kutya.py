import sqlite3

# --- 1. Adatbázis létrehozása és csatlakozás ---
# A 'Kutyak.db' fájl létrehozásra kerül, ha még nem létezik.
try:
    conn = sqlite3.connect('Kutyak.db')
    cursor = conn.cursor()
    print("Sikeresen csatlakozva a Kutyak.db adatbázishoz.")

    # --- 2. Tábla létrehozása ---
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS Kutyak (
        Id INTEGER PRIMARY KEY,
        Nev TEXT NOT NULL,
        Fajta TEXT NOT NULL,
        Kor INTEGER,
        GazdaNeve TEXT
    );
    """)
    print("A 'Kutyak' tábla sikeresen létrehozva (vagy már létezett).")

    # --- 3. Adatok beillesztése (10 kutya) ---
    kutyak_adatok = [
        ("Mancs", "Magyar Vizsla", 5, "Nagy Anna"),
        ("Blöki", "Tacskó", 8, "Kovács Béla"),
        ("Rex", "Német Juhász", 3, "Szabó Cecília"),
        ("Pötyi", "Jack Russell Terrier", 2, "Tóth Dénes"),
        ("Lucky", "Golden Retriever", 7, "Horváth Edit"),
        ("Füles", "Beagle", 4, "Kiss Ferenc"),
        ("Bella", "Yorkshire Terrier", 1, "Varga György"),
        ("Samu", "Labrador", 6, "Molnár Helga"),
        ("Tappancs", "Shih Tzu", 9, "Papp István"),
        ("Kugli", "Bichon Havanese", 3, "Balogh Júlia")
    ]

    # Az adatok beillesztése, elkerülve a duplikációt az Id-n kívül
    for kutya in kutyak_adatok:
        # Ellenőrizzük, hogy létezik-e már ilyen nevű és fajtájú kutya
        cursor.execute("SELECT * FROM Kutyak WHERE Nev=? AND Fajta=?", (kutya[0], kutya[1]))
        if cursor.fetchone() is None:
            cursor.execute("INSERT INTO Kutyak (Nev, Fajta, Kor, GazdaNeve) VALUES (?, ?, ?, ?)", kutya)

    conn.commit()
    print("10 kutya adatai sikeresen beillesztve (ha nem léteztek).")

    # --- 4. Lekérdezések végrehajtása (3 db) ---

    print("\n--- 🐾 Lekérdezés 1: Az ÖSSZES kutya lekérdezése ---")
    cursor.execute("SELECT * FROM Kutyak")
    osszes_kutya = cursor.fetchall()
    for kutya in osszes_kutya:
        print(kutya)

    print("\n--- 🐾 Lekérdezés 2: Azok a kutyák, amelyek 5 évesnél fiatalabbak ---")
    cursor.execute("SELECT Nev, Fajta, Kor FROM Kutyak WHERE Kor < 5")
    fiatal_kutyak = cursor.fetchall()
    for kutya in fiatal_kutyak:
        print(f"Név: {kutya[0]}, Fajta: {kutya[1]}, Kor: {kutya[2]}")

    print("\n--- 🐾 Lekérdezés 3: Azok a kutyák, akiknek a gazdája 'Anna'-ra végződik (pl. Nagy Anna) ---")
    cursor.execute("SELECT Nev, GazdaNeve FROM Kutyak WHERE GazdaNeve LIKE '%Anna'")
    anna_gazdas_kutyak = cursor.fetchall()
    for kutya in anna_gazdas_kutyak:
        print(f"Kutya neve: {kutya[0]}, Gazda neve: {kutya[1]}")

except sqlite3.Error as e:
    print(f"Hiba történt az SQLite művelet során: {e}")

finally:
    # --- 5. Kapcsolat bezárása ---
    if conn:
        conn.close()
        print("\nAz adatbázis kapcsolat bezárva.")