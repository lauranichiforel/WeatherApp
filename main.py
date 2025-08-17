from datetime import datetime, timedelta
from Manager import Manager
from TemperatureDiagram import TemperatureDiagram
from HumidityDiagram import HumidityDiagram
from WindDiagram import WindDiagram
from RetrospectionDiagram import RetrospectionDiagram

subject = Manager.GetInstance()

def main():
    city = subject.get_city()
    now = datetime.now()
    temp = subject.takeAll(city, 'temperatura')
    humidity = subject.takeAll(city, 'umiditate')
    windSpeed = subject.takeAll(city, 'vitezaVant')

    averageTemperature = sum(temp)/len(temp)
    averageHumidity = sum(humidity)/len(humidity)
    averageWindSpeed = sum(windSpeed)/len(windSpeed)

    temp_today = subject.take(str(now.strftime("%Y-%m-%d")), city, 'temperatura')
    humidity_today = subject.take(str(now.strftime("%Y-%m-%d")), city, 'umiditate')
    windSpeed_today = subject.take(str(now.strftime("%Y-%m-%d")), city, 'vitezaVant')
    windDirection_today = subject.take(str(now.strftime("%Y-%m-%d")), city, 'directieVant')

    now -= timedelta(days=1)
    yesterday = now.strftime("%Y-%m-%d")
    now += timedelta(days=2)
    tomorrow = now.strftime("%Y-%m-%d")

    temp_yesterday = subject.take(str(yesterday), city, 'temperatura')
    temp_tomorrow = subject.take(str(tomorrow), city, 'temperatura')

    humidity_yesterday = subject.take(str(yesterday), city, 'umiditate')
    humidity_tomorrow = subject.take(str(tomorrow), city, 'umiditate')

    windSpeed_yesterday = subject.take(str(yesterday), city, 'vitezaVant')
    windSpeed_tomorrow = subject.take(str(tomorrow), city, 'vitezaVant')

    windDirection_yesterday = subject.take(str(yesterday), city, 'directieVant')
    windDirection_tomorrow = subject.take(str(tomorrow), city, 'directieVant')

    observer1 = TemperatureDiagram(city)
    subject.attach(observer1)
    subject.SetState(temp_yesterday, temp_today, temp_tomorrow, 0, 0, 0)
    subject.detach(observer1)

    observer2 = HumidityDiagram(city)
    subject.attach(observer2)
    subject.SetState(humidity_yesterday, humidity_today, humidity_tomorrow, 0, 0, 0)
    subject.detach(observer2)

    observer3 = WindDiagram(city)
    subject.attach(observer3)
    subject.SetState(windSpeed_yesterday, windSpeed_today, windSpeed_tomorrow, windDirection_yesterday, windDirection_today, windDirection_tomorrow)
    subject.detach(observer3)

    observer4 = RetrospectionDiagram(city)
    subject.attach(observer4)
    observer4.set_informatie(averageTemperature, averageHumidity, averageWindSpeed)
    observer4.compare()
    subject.SetState(temp, humidity, windSpeed, 0, 0, 0)

if __name__ == "__main__":
    main()
