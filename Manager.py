import sqlite3
import requests
import geopandas as gpd
import matplotlib.pyplot as plt
from Subject import Subject

class Manager(Subject):
    _instance = None

    @staticmethod
    def GetInstance():
        if Manager._instance is None:
            Manager._instance = Manager()
        return Manager._instance

    def __init__(self):
        super().__init__()
        self._state = ('', '', '', '', '', '')
        self.data = []

    def GetState(self):
        return self._firstData, self._secondData, self._thirdData, self._windYesterday, self._windToday, self._windTomorrow

    def SetState(self, firstData, secondData, thirdData, windYesterday, windToday, windTomorrow):
        self._firstData = firstData
        self._secondData= secondData
        self._thirdData = thirdData
        self._windYesterday = windYesterday
        self._windToday = windToday
        self._windTomorrow = windTomorrow
        self.notify()

    def take(self, date, city, argument):
        conexiune = sqlite3.connect('istoricMeteooo.db')
        cursor = conexiune.cursor()
        query = f"SELECT id, {argument} FROM DatePrezise WHERE data LIKE ? ESCAPE '\\' and oras LIKE ? ESCAPE '\\'"
        date = "%" + date.replace("%", "\\%") + "%"
        city = "%" + city.replace("%", "\\%") + "%"
        cursor.execute(query, (date, city,))
        tabel = cursor.fetchall()
        lista = []
        if len(tabel) >= 8:
            sortedTabel = sorted(tabel, key = lambda x: x[0], reverse = True)
            consecutiveValues = []
            consecutiveCount = 1
            for item in range(len(sortedTabel) - 1):
                currentID = sortedTabel[item][0]
                nextID = sortedTabel[item + 1][0]
                if nextID == currentID - 1:
                    consecutiveCount += 1
                else:
                    consecutiveCount = 1

                if consecutiveCount == 8:
                    consecutiveValues = sortedTabel[item - 6: item + 2]
                    break

            if len(consecutiveValues) == 8:
                for row in consecutiveValues:
                    lista.append(row[1])
            else:
                print("Nu s-au găsit 8 valori consecutive care să respecte condițiile.")
        else:
            print("Nu sunt suficiente înregistrări care să respecte condițiile.")
        lista.reverse()
        conexiune.close()
        tabel = lista
        return tabel

    def takeAll(self, city, argument):
        conexiune = sqlite3.connect('istoricMeteooo.db')
        cursor = conexiune.cursor()
        query = f"SELECT {argument} FROM DateExacte WHERE oras LIKE ? ESCAPE '\\'"

        city = city.replace("%", "\\%") + "%"
        cursor.execute(query, (city,))
        tabel = [row[0] for row in cursor.fetchall()]
        return tabel

    def takeNow(self, city, argument1, argument2):
        url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid=6e6fd88a8cded53cb47e19c198e5e554&units=metric"
        raspuns = requests.get(url).json()
        return raspuns[argument1][argument2]

    def get_city(self):
        shapefile_path = "ro_judete_poligon.shp"
        data = gpd.read_file(shapefile_path)
        judete =             ['Arad', 'Arges', 'Bacau', 'Bihor', 'Bistriţa', 'Botosani', 'Braila', 'Buzau', 'Caraş-Severin', 'Constanța', 'Galati', 'Harghita', 'Ialomiţa', 'Maramureş County', 'Mehedinţi', 'Mureş', 'Prahova', 'Satu Mare', 'Sibiu', 'Suceava', 'Timiş', 'Tulcea', 'Vaslui', 'Valcea', 'Vrancea', 'Gorj', 'Hunedoara', 'Alba Iulia', 'Cluj', 'Salaj', 'Călăraşi', 'Iasi', 'Neamţ', 'Braşov', 'Covasna', 'Teleorman', 'Dâmboviţa', 'Olt County', 'Dolj', 'Giurgiu', 'Bucharest', 'Ilfov']

        nume_personalizate = ['Arad', 'Arges', 'Bacau', 'Bihor', 'Bistriţa', 'Botosani', 'Braila', 'Buzau', 'Caraş-Severin', 'Constanța', 'Galati', 'Harghita', 'Ialomiţa', 'Maramureş', 'Mehedinţi', 'Mureş', 'Prahova', 'Satu Mare', 'Sibiu', 'Suceava', 'Timiş', 'Tulcea', 'Vaslui', 'Valcea', 'Vrancea', 'Gorj', 'Hunedoara', 'Alba', 'Cluj', 'Sălaj', 'Călăraşi', 'Iasi', 'Neamţ', 'Braşov', 'Covasna', 'Teleorman', 'Dâmboviţa', 'Olt', 'Dolj', 'Giurgiu', 'Bucharest', 'Ilfov']

        fig, ax = plt.subplots(figsize=(17, 10))
        data.plot(ax=ax, cmap='Set3', edgecolor='k')

        for idx, row in data.iterrows():
            nume_personalizat = nume_personalizate[idx]
            plt.annotate(text=nume_personalizat, xy=row['geometry'].centroid.coords[0], ha='center', weight='bold', wrap=True)

        ax.set_title("Harta României - Județe")
        ax.set_aspect('equal')
        plt.axis('off')
        city = ""

        def on_click(event):
            nonlocal city
            x, y = event.xdata, event.ydata
            point = gpd.points_from_xy([x], [y])
            for idx, row in data.iterrows():
                polygon = row['geometry']
                if polygon.contains(point[0]):
                    city = nume_personalizate[idx]
                    print(f"Ai selectat județul {city}.")
                    fig.canvas.mpl_disconnect(cid)
                    plt.close(fig)
                    break

        cid = fig.canvas.mpl_connect('button_press_event', on_click)

        plt.show()
        return city













