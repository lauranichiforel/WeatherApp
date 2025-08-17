import matplotlib.pyplot as plt
import numpy as np
from Observer import Observer

class WindDiagram(Observer):
    def __init__(self, city):
        self.city = city

    def update(self, subject):
        initialSize = 50
        newSize = initialSize * 2
        nameOx = ['00:00', '03:00', '06:00', '09:00', '12:00', '15:00', '18:00', '21:00']
        firstData = subject.GetState()[0]
        secondData = subject.GetState()[1]
        thirdData = subject.GetState()[2]
        windYesterday = subject.GetState()[3]
        windToday = subject.GetState()[4]
        windTomorrow = subject.GetState()[5]

        fig, ax = plt.subplots()
        ax.scatter(nameOx, firstData, newSize, label = "Ieri")
        ax.scatter(nameOx, secondData, newSize, label = "Astăzi")
        ax.scatter(nameOx, thirdData, newSize, label = "Mâine")

        for hour, speedYesterday, speedToday, speedTomorrow, directionYesterday, directionToday, directionTomorrow in zip(nameOx, firstData, secondData, thirdData, windYesterday, windToday, windTomorrow):
            windYesterday = np.deg2rad(directionYesterday)
            windToday = np.deg2rad(directionToday)
            windTomorrow = np.deg2rad(directionTomorrow)
            arrowLengthYesterday = 0.9 * speedYesterday * 0.15 * np.cos(windYesterday)
            arrowLengthToday = 0.9 * speedToday * 0.15 * np.cos(windToday)
            arrowLengthTomorrow = 0.9 * speedTomorrow * 0.15 * np.cos(windTomorrow)
            arrowHeightYesterday = 0.9 * speedYesterday * 0.15 * np.sin(windYesterday)
            arrowHeightToday = 0.9 * speedToday * 0.15 * np.sin(windToday)
            arrowHeightTomorrow = 0.9 * speedTomorrow * 0.15 * np.sin(windTomorrow)
            ax.arrow(nameOx.index(hour), speedYesterday, arrowLengthYesterday, arrowHeightYesterday, head_width = 0.1, head_length = 0.3, fc = 'blue', ec = 'black')
            ax.arrow(nameOx.index(hour), speedToday, arrowLengthToday, arrowHeightToday, head_width = 0.1, head_length = 0.3, fc = 'orange', ec = 'black')
            ax.arrow(nameOx.index(hour), speedTomorrow, arrowLengthTomorrow, arrowHeightTomorrow, head_width = 0.1, head_length = 0.3, fc = 'green', ec = 'black')


        for item in range(len(firstData)):
            plt.annotate("{:.2f}".format(firstData[item]), xy=(nameOx[item], firstData[item]), xytext=(7, 0), textcoords='offset points')
            plt.annotate("{:.2f}".format(secondData[item]), xy=(nameOx[item], secondData[item]), xytext=(7, 0), textcoords='offset points')
            plt.annotate("{:.2f}".format(thirdData[item]), xy=(nameOx[item], thirdData[item]), xytext=(7, 0), textcoords='offset points')

        plt.xlabel("ORA")
        plt.ylabel("Viteza Vânt (km/h)")
        plt.title('VITEZA VÂNTULUI')
        speedNow = subject.takeNow(self.city, 'wind', 'speed')
        fig.suptitle("Viteza și direcția vântului în orașul " + self.city + " ACUM: " + str(speedNow) + " km/h")
        plt.legend()
        fig.set_size_inches(11,7)
        plt.show()