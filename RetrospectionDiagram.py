import matplotlib.pyplot as plt
from Observer import Observer

class RetrospectionDiagram(Observer):
    def __init__(self, city):
        self.city = city
        self.averageTemperature = None
        self.averageHumidity = None
        self.averageWindSpeed = None

    def set_informatie(self, temperature, humi, wind):
        self.averageTemperature = temperature
        self.averageHumidity = humi
        self.averageWindSpeed = wind

    def compare(self):
        if self.averageTemperature < 10:
            if self.averageHumidity <= 40:
                if self.averageWindSpeed < 15:
                    self.string = "Temperatură rece și uscată."
                else:
                    self.string = "Viteza vântului prea mare."
            elif 40 < self.averageHumidity <= 70:
                self.string = "Temperatură răcoroasă."
            elif self.averageHumidity > 70:
                self.string = "Temperatură rece și umedă."
        elif 10 < self.averageTemperature <= 18:
            if  self.averageHumidity <= 30:
                if self.averageWindSpeed < 15:
                    self.string = "Temperatură moderată, dar uscată."
                else:
                    self.string = "Viteza vântului este prea mare."
            elif 30 < self.averageHumidity <= 60:
                self.string = "Temperatură moderată."
            elif self.averageHumidity > 60:
                self.string = "Temperatură moderată, dar umedă."
        elif 18 < self.averageTemperature <= 26:
            if  self.averageHumidity <= 30:
                if self.averageWindSpeed < 15:
                    self.string = "Temperatură caldă și uscată."
                else:
                    self.string = "Viteza vântului este prea mare."
            elif 30 < self.averageHumidity <= 60:
                self.string = "Temperatură calduroasă."
            elif self.averageHumidity > 60:
                self.string = "Temperatură caldă, dar umedă."
        elif  self.averageTemperature > 26:
            if  self.averageHumidity <= 30:
                if self.averageWindSpeed < 15:
                    self.string = "Temperatură foarte caldă."
                else:
                    self.string = "Viteza vântului este prea mare."
            elif 30 < self.averageHumidity <= 60:
                self.string = "Temperatură foarte caldă."
            elif self.averageHumidity > 60:
                self.string = "Temperatură foarte caldă, dar umedă."
        else:
            self.string = "Temperatura exterioară nu se încadrează în intervalul optim."

    def update(self, subject):
        firstData = subject.GetState()[0]
        secondData = subject.GetState()[1]
        thirdData = subject.GetState()[2]

        fig, subgraphs = plt.subplots(3, 1, figsize=(13, 7))
        subgraphs[0].plot(firstData, label = "Retrospectiva temperaturii" )
        subgraphs[0].set_ylabel('Temperatura (°C)')

        subgraphs[1].plot(secondData, label = "Retrospectiva umidității", color = 'green' )
        subgraphs[1].set_ylabel('Umiditatea (%)')

        subgraphs[2].plot(thirdData, label = "Retrospectiva vitezei vântului", color = 'red')
        subgraphs[2].set_ylabel('Viteza Vant (km/h)')
        fig.suptitle('RETROSPECTIVA ultimelor două luni pentru orașul '+ self.city)
        subgraphs[0].set_title('TEMPERATURA MEDIE: ' + str(self.averageTemperature)[:5] +"°C" +".  " + self.string)

        subgraphs[0].legend()
        subgraphs[1].legend()
        subgraphs[2].legend()

        plt.show()

