import sqlite3
import requests
from datetime import datetime
'''
conexiune= sqlite3.connect('istoricMeteooo.db')
cursor = conexiune.cursor()
cursor.execute("ALTER TABLE DatePrezise ADD COLUMN directieVant DOUBLE;")

cursor.execute(
    CREATE TABLE DatePrezise (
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

orase=['Arad', 'Arges', 'Bacau', 'Bihor', 'Bistriţa', 'Botosani', 'Braila', 'Buzau', 'Caraş-Severin', 'Constanța', 'Galati', 'Harghita', 'Ialomiţa', 'Maramureş County', 'Mehedinţi', 'Mures', 'Prahova', 'Satu Mare', 'Sibiu', 'Suceava', 'Timiş', 'Tulcea', 'Vaslui', 'Valcea', 'Vrancea', 'Gorj', 'Hunedoara', 'Alba Iulia', 'Cluj', 'Salaj', 'Călăraşi', 'Iasi', 'Neamţ', 'Braşov', 'Covasna', 'Teleorman', 'Dâmboviţa', 'Olt County', 'Dolj', 'Giurgiu', 'Bucharest', 'Ilfov']
cheieAPI = '6e6fd88a8cded53cb47e19c198e5e554'
for oras in orase:
    url = f"http://api.openweathermap.org/data/2.5/forecast?q={oras}&appid={cheieAPI}&units=metric"
    raspuns = requests.get(url).json()

    for info in raspuns['list']:
            data = datetime.strptime(info['dt_txt'], '%Y-%m-%d %H:%M:%S')
            oras = raspuns["city"]["name"]
            temperatura = info["main"]["temp"]
            umiditate = info["main"]["humidity"]
            viteza_vant = info["wind"]["speed"]
            directie_vant = info["wind"]["deg"]

            conexiune = sqlite3.connect('istoricMeteooo.db')
            cursor = conexiune.cursor()

            cursor.execute('''
                INSERT INTO DatePrezise (oras, data, temperatura, umiditate, vitezaVant, directieVant)
                VALUES (?, ?, ?, ?, ?, ?)
            ''', (oras, data, temperatura, umiditate, viteza_vant, directie_vant))

            conexiune.commit()
            conexiune.close()

conexiune = sqlite3.connect('istoricMeteooo.db')
cursor = conexiune.cursor()

cursor.execute('SELECT * FROM DatePrezise')
tabel = cursor.fetchall()

for linie in tabel:
    print(linie)

conexiune.close()

