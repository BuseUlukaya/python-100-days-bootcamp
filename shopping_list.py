file_name = "shopping_list.txt"
try:
    with open(file_name, "w", encoding = "utf-8") as file:
        file.write("Milk\n")
        file.write("Bread\n")
        file.write("Egg\n")
        file.write("Cheese\n")
    with open(file_name, "a", encoding = "utf-8") as file:
        file.write("Tomato\n")
        file.write("Coffee\n")
    with open(file_name, "r", encoding = "utf-8") as file:
        needs = file.readlines()

    for index, product in enumerate(needs, start=1):
        print(index, "-", product.strip())
    print("Products with more than five characters:")
    for product in needs:
        clean_product = product.strip()
        if len(clean_product) > 5:
            print(clean_product)

except FileNotFoundError:
    print("Error: The file was not found.")

except PermissionError:
    print("Error: You do not have permission to access the file.")

except OSError as error:
    print("File operation error:", error)

else:
    print("All file operations were completed successfully.")

finally:
    print("The program has finished.")