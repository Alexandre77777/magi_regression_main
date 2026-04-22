import requests

# URL API
url = 'https://dpo-regression.onrender.com/predict'

# Сбор данных от пользователя
print("Введите параметры для прогноза цены на жильё.")

MedInc = float(input("Медианный доход: "))
HouseAge = float(input("Средний возраст жилья: "))
AveRooms = float(input("Общее кол-во комнат: "))
AveBedrms = float(input("Общее кол-во спален: "))
Population = float(input("Население: "))
AveOccup = float(input("Кол-во домохозяйств: "))
Latitude = float(input("Широта: "))
Longitude = float(input("Долгота: "))

# Создание словаря с данными
data = {
    "MedInc": MedInc,
    "HouseAge": HouseAge,
    "AveRooms": AveRooms,
    "AveBedrms": AveBedrms,
    "Population": Population,
    "AveOccup": AveOccup,
    "Latitude": Latitude,
    "Longitude": Longitude
}

# Отправка POST-запроса к API
response = requests.post(url, json=data)

# Обработка ответа
if response.status_code == 200:
    try:
        result = response.json()
        prediction = result.get('prediction')
        if prediction is not None:
            print(f'Прогнозируемая цена: {prediction*1000:.2f}$')
        else:
            print("Ошибка! Ответ API не содержит прогноз!")
    except ValueError:
        print("Ошибка! Ответ API не является валидным JSON!")
else:
    print(f"Ошибка! API вернул статус: {response.status_code}")