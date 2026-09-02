file_name = "weather.txt"
try:
    with open(file_name, "w", encoding = "utf-8") as file:
        file.write("Ankara,24\n")
        file.write("İstanbul,26\n")
        file.write("Erzurum,18\n")
        file.write("Antalya,31\n")
    with open(file_name, "a", encoding = "utf-8") as file:
        file.write("İzmir,29\n")
    with open(file_name, "r", encoding = "utf-8") as file:
        cities = file.readlines()
        all_cities = cities.strip()
        
        