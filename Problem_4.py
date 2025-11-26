import json

def temperature_report():
    with open("temps.json") as file:
            data = json.load(file)

    averages = {}

    for country in data: 
        avg = sum(data[country])/len(data[country])
        data[country] = avg
        averages["averages"] = data

    hottest = max(data, key=lambda x: data[x])
    coldest = min(data, key=lambda x: data[x])

    averages["hottest"] = hottest
    averages["coldest"] = coldest

    print(averages)

temperature_report()


# Natija shakli:
# {
#     "averages": {
#         "toshkent": 12.0,
#         "samarkand": 8.2,
#         "buxoro": 9.4
#     },
#     "hottest": "toshkent",
#     "coldest": "samarkand"
# }
