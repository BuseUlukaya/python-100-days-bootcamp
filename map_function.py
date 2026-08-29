def controlString(string):
    return "Buse" in string

myStringList = ["Buse", "Buse Ulukaya", "Ulukaya", "Ulusoy"]
result = list(map(controlString, myStringList))
print(result)