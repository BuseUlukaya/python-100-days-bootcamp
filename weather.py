file_name = "weather.txt"

try:
    with open(file_name, "w", encoding="utf-8") as file:
        file.write("Ankara,24\n")
        file.write("İstanbul,26\n")
        file.write("Erzurum,18\n")
        file.write("Antalya,31\n")

    with open(file_name, "a", encoding="utf-8") as file:
        file.write("İzmir,29\n")

    with open(file_name, "r", encoding="utf-8") as file:
        all_cities = file.readlines()

        for line in all_cities:
            city, degree = line.strip().split(",")
            print(f"The temperature in {city} is {degree}°C.")

except FileNotFoundError:
    print("Error: The file was not found.")

except PermissionError:
    print("Error: You do not have permission to access the file.")

except ValueError as error:
    print("Invalid city or temperature format:", error)

except OSError as error:
    print("File operation error:", error)

else:
    print("All file operations were completed successfully.")

finally:
    print("The program has finished.")