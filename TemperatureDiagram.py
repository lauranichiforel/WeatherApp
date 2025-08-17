import matplotlib.pyplot as plt
from Observer import Observer

class TemperatureDiagram(Observer):
    def __init__(self, city):
        self.city = city

    def update(self, subject):
        nameOx = ['00:00', '03:00', '06:00', '09:00', '12:00', '15:00', '18:00', '21:00']
        firstData = subject.GetState()[0]
        secondData = subject.GetState()[1]
        thirdData = subject.GetState()[2]

        fig = plt.figure(figsize=(11, 7))

        plt.plot(nameOx, firstData, label = "Ieri", marker='o', linestyle='-')
        plt.plot(nameOx, secondData, label = "Astăzi", marker='o', linestyle='-')
        plt.plot(nameOx, thirdData, label = "Mâine", marker='o', linestyle='-')

        for item in range(len(firstData)):
            plt.annotate(str(firstData[item]), xy=(nameOx[item], firstData[item]), xytext=(5, 0), textcoords='offset points')
            plt.annotate(str(secondData[item]), xy=(nameOx[item], secondData[item]), xytext=(5, 0), textcoords='offset points')
            plt.annotate(str(thirdData[item]), xy=(nameOx[item], thirdData[item]), xytext=(5, 0), textcoords='offset points')

        plt.xlabel("ORA")
        plt.ylabel("Temperatură (°C)")
        plt.title('TEMPERATURA')
        tempNow = subject.takeNow(self.city, 'main', 'temp')
        fig.suptitle("Temperatura în orașul "+ self.city + " ACUM: " + str(tempNow) +"°C")
        plt.legend()
        plt.show()