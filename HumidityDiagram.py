import matplotlib.pyplot as plt
import numpy as np
from Observer import Observer

class HumidityDiagram(Observer):
    def __init__(self, city):
        self.city = city

    def update(self, subject):
        nameOx = ['00:00', '03:00', '06:00', '09:00', '12:00', '15:00', '18:00', '21:00']
        firstData = subject.GetState()[0]
        secondData = subject.GetState()[1]
        thirdData = subject.GetState()[2]

        fig, ax = plt.subplots()
        bar_width = 0.35

        ax.bar(nameOx, firstData, bar_width, label = "Ieri")
        ax.bar(nameOx, secondData, bar_width, bottom = firstData, label="Astăzi")
        ax.bar(nameOx, thirdData, bar_width, bottom = np.array(firstData) + np.array(secondData), label="Mâine")

        for item, x, y, z in zip(range(len(nameOx)), firstData, secondData, thirdData):
            ax.annotate(int(x), xy=(item - 0.2, x / 2), color='black', ha='center', va='center')
            ax.annotate(int(y), xy=(item - 0.2, x + y / 2), color='black', ha='center', va='center')
            ax.annotate(int(z), xy=(item - 0.2, x + y + z / 2), color='black', ha='center', va='center')

        plt.xlabel("ORA")
        plt.ylabel("Umiditate (%)")
        plt.title('UMIDITATEA')
        humidityNow = subject.takeNow(self.city, 'main', 'humidity')
        fig.suptitle("Umiditatea în orașul " + self.city + " ACUM: " + str(humidityNow) + "%")
        plt.legend()
        fig.set_size_inches(11,7)
        plt.show()
