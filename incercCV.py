import datetime
import sqlite3

# Conectează-te la baza de date
conn = sqlite3.connect("istoricMeteooo.db")
cursor = conn.cursor()

# Obține predicțiile disponibile în baza de date pentru ziua anterioară
moment_rulare = datetime.datetime.now() - datetime.timedelta(days=1)

cursor.execute("SELECT temperatura, data, oras FROM DatePrezise WHERE DATE(data) = DATE(?)", (moment_rulare,))
predicitii = cursor.fetchall()

valoare_prezisa_cea_mai_apropiata = None
diferenta_minima = datetime.timedelta.max

oras_dorit = input("Introduceți orașul dorit: ")

for temperatura, timp_prezis_str, oras in predicitii:
    if oras == oras_dorit:
        timp_prezis = datetime.datetime.strptime(timp_prezis_str, "%Y-%m-%d %H:%M:%S")
        diferenta = abs(timp_prezis - moment_rulare)
        if diferenta < diferenta_minima:
            diferenta_minima = diferenta
            valoare_prezisa_cea_mai_apropiata = temperatura

# Obține datele exacte pentru ziua anterioară și orașul dorit
cursor.execute("SELECT temperatura FROM DateExacte WHERE DATE(data) = DATE(?) AND oras = ?", (moment_rulare, oras_dorit))
date_exacte = cursor.fetchone()

if date_exacte is not None:
    date_exacte = date_exacte[0]
else:
    print("Nu s-au găsit date exacte pentru momentul rulării.")

# Calculul erorii
if valoare_prezisa_cea_mai_apropiata is not None and date_exacte is not None:
    eroare_absoluta = abs(valoare_prezisa_cea_mai_apropiata - date_exacte)
else:
    eroare_absoluta = None
    print("Nu s-au putut calcula datele de eroare.")

# Afișează rezultatele
print("Cea mai apropiată valoare prezisă în funcție de momentul rulării:", valoare_prezisa_cea_mai_apropiata)
print("Datele exacte pentru ziua de ieri și orașul", oras_dorit, ":", date_exacte)
if eroare_absoluta is not None:
    print("Eroare absolută:", eroare_absoluta)

# Închide conexiunea cu baza de date
conn.close()



