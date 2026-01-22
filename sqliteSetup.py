import sqlite3
from datetime import datetime

conn = sqlite3.connect('database.db')
cursor = conn.cursor()

try:
    # Tabela driver
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS driver (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL
        )
    ''')
    
    # Tabela event
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS event (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            eventName TEXT NOT NULL UNIQUE
        )
    ''')
    
    # Tabela time
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS time (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            eventTimeId DATETIME NOT NULL
        )
    ''')
    
    # Tabela lineup
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS lineup (
            lineupId INTEGER PRIMARY KEY AUTOINCREMENT,
            driverId INTEGER NOT NULL,
            eventNameId INTEGER NOT NULL,
            eventTime INTEGER NOT NULL,
            FOREIGN KEY (driverId) REFERENCES driver(id),
            FOREIGN KEY (eventNameId) REFERENCES event(id),
            FOREIGN KEY (eventTime) REFERENCES time(id)
        )
    ''')
    
    conn.commit()
    print(" Tabele utworzone")
    
    # Dodawanie sample danych
    # Kierowcy
    drivers = [
        ('Lewis Hamilton',),
        ('Max Verstappen',),
        ('Carlos Sainz',),
        ('George Russell',)
    ]
    
    cursor.executemany("INSERT OR IGNORE INTO driver (name) VALUES (?)", drivers)
    conn.commit()
    print(" Kierowcy dodani")
    
    # Eventy
    events = [
        ('F1 Monaco Grand Prix',),
        ('F1 Singapore Grand Prix',),
        ('F1 Monza Grand Prix',)
    ]
    
    cursor.executemany("INSERT OR IGNORE INTO event (eventName) VALUES (?)", events)
    conn.commit()
    print(" Eventy dodane")
    
    # Czasy
    times = [
        ('2026-05-23 14:00:00',),
        ('2026-09-27 18:00:00',),
        ('2026-09-06 14:00:00',)
    ]
    
    cursor.executemany("INSERT OR IGNORE INTO time (eventTimeId) VALUES (?)", times)
    conn.commit()
    print(" Czasy dodane")
    
    # Lineups
    lineups = [
        (1, 1, 1),
        (2, 1, 1),
        (3, 2, 2),
        (4, 3, 3)
    ]
    
    cursor.executemany("INSERT OR IGNORE INTO lineup (driverId, eventNameId, eventTime) VALUES (?, ?, ?)", lineups)
    conn.commit()
    print("✓ Lineups dodane")
    
    # Wyświetl dane
    print("\n=== DANE W BAZIE ===\n")
    
    cursor.execute('''
        SELECT l.lineupId, d.name, e.eventName, t.eventTimeId 
        FROM lineup l
        JOIN driver d ON l.driverId = d.id
        JOIN event e ON l.eventNameId = e.id
        JOIN time t ON l.eventTime = t.id
    ''')
    
    results = cursor.fetchall()
    for row in results:
        print(f"Lineup ID: {row[0]} | Kierowca: {row[1]} | Event: {row[2]} | Czas: {row[3]}")
    
    print("\n Wszystko gotowe!")
    
except Exception as e:
    print(f" Błąd: {e}")
    
finally:
    conn.close()
