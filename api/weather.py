import requests

URL = "https://api.open-meteo.com/v1/forecast"

cities = {
    "Ranchi": (23.34, 85.31),
    "Delhi": (28.61, 77.21),
    "Mumbai": (19.08, 72.88),
}


def get_weather(lat, lon):
    params = {"latitude": lat, "longitude": lon, "current_weather": "true"}
    try:
        response = requests.get(URL, params=params, timeout=10)
    except requests.exceptions.Timeout:
        print("Server too slow, try again")
        return None
    except requests.exceptions.ConnectionError:
        print("No internet connection")
        return None
    except requests.exceptions.RequestException as e:
        print("Request failed:", e)
        return None

    if response.status_code != 200:
        print("Failed with status", response.status_code)
        return None

    return response.json()["current_weather"]


def show_weather(city, lat, lon):
    weather = get_weather(lat, lon)
    if weather is None:
        return
    time_of_day = "day" if weather["is_day"] else "night"
    print(f"{city}: {weather['temperature']} C, "
          f"wind {weather['windspeed']} km/h, {time_of_day}")


def main():
    print("Cities:", ", ".join(cities))
    while True:
        name = input("\nEnter city (or 'all', 'exit'): ").strip().title()

        if name == "Exit":
            print("Bye!")
            break
        elif name == "All":
            for city,(lat, lon) in cities.items():
                show_weather(city, lat, lon)
        elif name in cities:
            lat, lon = cities[name]
            show_weather(name, lat, lon)
        else:
            print("City not found")


if __name__ == "__main__":
    main()




# import requests


# url = "https://api.open-meteo.com/v1/forecast"

# def get_weather(lat, lon):
#     try:
#         params={"latitude":lat,
#             "longitude":lon,
#             "current_weather":"true"}
#         r = requests.get(url, params=params, timeout=10)
#     except requests.exceptions.Timeout:
#         print("Server too slow, try again")
#         return None
#     except requests.exceptions.ConnectionError:
#         print("No internet connection")
#         return None
#     except requests.exceptions.RequestException as e:
#         print("Request failed:", e)
#         return None
#     if r.status_code != 200:
#         print("Failed with", r.status_code)
#         return None
#     return r.json()

# cities = {
#     "Ranchi": (23.34, 85.31),
#     "Delhi": (28.61, 77.21),
#     "Mumbai": (19.08, 72.88),
# }

# for city, (lat, lon) in cities.items():
#     # params={"latitude":lat,
#     #             "longitude":lon,
#     #             "current_weather":"true"}
    
#     response=get_weather(lat, lon)
#     if(response):
#         # data = response.json()
#         weather = response["current_weather"]

#         print(city)
#         print(weather["temperature"],weather["windspeed"], 
#             "night" if weather["is_day"] == 0 else "day",)


# while True:
#     City=input("Enter the City name: ")
#     for city, (lat, lon) in cities.items():
#     # params={"latitude":lat,
#     #             "longitude":lon,
#     #             "current_weather":"true"}
    
#     response=get_weather(lat, lon)
#     if(response):
#         # data = response.json()
#         weather = response["current_weather"]

#         print(city)
#         print(weather["temperature"],weather["windspeed"], 
#             "night" if weather["is_day"] == 0 else "day",)


#         # print(city)
#         # print(response.json())
#         # print(response.json()["current_weather"]["temperature"])
#         # print(response.json()["current_weather"]["windspeed"])
#         # print(response.json()["current_weather"]["is_day"])