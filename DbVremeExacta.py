import sqlite3
import requests
from datetime import datetime

'''
conexiune= sqlite3.connect('istoricMeteooo.db')
cursor = conexiune.cursor()
cursor.execute("ALTER TABLE DateExacte ADD COLUMN directieVant DOUBLE;")

cursor.execute(
    CREATE TABLE DateExacte (
        id INTEGER PRIMARY KEY,
        oras STRING,
        data TIMESTAMP,
        temperatura DOUBLE,
        umiditate DOUBLE,
        vitezaVant DOUBLE
    )
)

conexiune.commit()
conexiune.close()
'''

orase=['Arad', 'Arges', 'Bacau', 'Bihor', 'Bistriţa', 'Botosani', 'Braila', 'Buzau', 'Caraş-Severin', 'Constanța', 'Galati', 'Harghita', 'Ialomiţa', 'Maramureş County', 'Mehedinţi', 'Mureş', 'Prahova', 'Satu Mare', 'Sibiu', 'Suceava', 'Timiş', 'Tulcea', 'Vaslui', 'Valcea', 'Vrancea', 'Gorj', 'Hunedoara', 'Alba Iulia', 'Cluj', 'Salaj', 'Călăraşi', 'Iasi', 'Neamţ', 'Braşov', 'Covasna', 'Teleorman', 'Dâmboviţa', 'Olt County', 'Dolj', 'Giurgiu', 'Bucharest', 'Ilfov']
for oras in orase:
    url = f"http://api.openweathermap.org/data/2.5/weather?q={oras}&appid=6e6fd88a8cded53cb47e19c198e5e554&units=metric"
    raspuns = requests.get(url).json()

    data = datetime.now()
    oras = raspuns["name"]
    temperatura = raspuns["main"]["temp"]
    umiditate = raspuns["main"]["humidity"]
    viteza_vant = raspuns["wind"]["speed"]
    directie_vant = raspuns["wind"]["deg"]

    conexiune = sqlite3.connect('istoricMeteooo.db')
    cursor = conexiune.cursor()
    query = '''
        INSERT INTO DateExacte (oras, data, temperatura, umiditate, vitezaVant, directieVant)
        VALUES (?, ?, ?, ?, ?, ?)
    '''
    cursor.execute(query, (oras, data, temperatura, umiditate, viteza_vant, directie_vant))

    conexiune.commit()
    conexiune.close()

conexiune = sqlite3.connect('istoricMeteooo.db')
cursor = conexiune.cursor()

cursor.execute('SELECT * FROM DateExacte')
tabel = cursor.fetchall()

for linie in tabel:
    print(linie)

conexiune.close()