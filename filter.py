def controlString(string):
    return "Buse" in string

myStringList = ["Buse", "Buse Ulukaya", "Ulukaya", "Ulusoy"]
result = list(filter(controlString, myStringList))
print(result)