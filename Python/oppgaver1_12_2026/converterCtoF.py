def converterCtoF(celsius):
    fahrenheit = (celsius * 9/5) + 32
    return fahrenheit

celsius = float(input("Skriv inn temperaturen i Celsius: "))
print(f"Temperaturen i Fahrenheit er: {converterCtoF(celsius)}")