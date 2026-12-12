# Weather Intelligence

import requests


def buscar_cidade():
    user = input("Digite a cidade que deseja buscar: ")

    url = "https://geocoding-api.open-meteo.com/v1/search"

    params = {
        "name": user,
        "count": 5,
        "language": "pt",
        "format": "json"
    }

    try:
        resposta = requests.get(url, timeout=5, params=params)
        resposta.raise_for_status()
        data = resposta.json()
        resultados = data["results"]

        for i, cidade in enumerate(resultados, start=1):
            print(i, "-", cidade["name"], cidade["country"])
        escolha = int(input("Escolha uma cidade: "))
        cidade = resultados[escolha - 1]

        if escolha < 1 or escolha > len(resultados):
            print("Escolha inválida!")
            return

        nome = cidade["name"]
        pais = cidade["country"]
        estado = cidade["admin1"]
        latitude = cidade["latitude"]
        longitude = cidade["longitude"]

    except (KeyError, IndexError):
        print("Cidade não encontrada.")
        return
    
    except requests.exceptions.RequestException as erro:
        print(f"Erro na requisição: {erro}")
        return
     
    else:
        print("CIDADE:", nome)
        print("ESTADO:", estado)
        print("PAÍS:", pais)
        print("LATITUDE:", latitude)
        print("LONGITUDE:", longitude)

    return latitude, longitude


def consultar_clima(latitude, longitude):
    url = "https://api.open-meteo.com/v1/forecast"

    params = {
        "latitude": latitude,
        "longitude": longitude,
        "current": [
            "temperature_2m",
            "relative_humidity_2m",
            "apparent_temperature",
            "wind_speed_10m"
        ],
        "timezone": "auto"
    }
    try:
        resposta = requests.get(url, timeout=5, params=params)
        resposta.raise_for_status()
        data = resposta.json()

        clima = data["current"]

        temperatura = clima["temperature_2m"]
        umidade = clima["relative_humidity_2m"]
        sensacao_termica = clima["apparent_temperature"]
        velocidade_vento = clima["wind_speed_10m"]
    except (KeyError, IndexError):
        print("Dados de clima indisponíveis.")
    except requests.exceptions.RequestException as erro:
        print(f"Erro: {erro}")
    else:
        print("Temperatura:", temperatura, "°C")
        print("Umidade:", umidade, "%")
        print("Sensação térmica:", sensacao_termica, "°C")
        print("Velocidade do vento:", velocidade_vento, "km/h")

        return {
         "temperatura": temperatura,
         "umidade": umidade,
         "sensacao_termica": sensacao_termica,
         "velocidade_vento": velocidade_vento
    }


def main():
    coordenadas = buscar_cidade()

    if coordenadas is None:
        return

    latitude, longitude = coordenadas

    clima = consultar_clima(latitude, longitude)


if __name__ == "__main__":
    main()
