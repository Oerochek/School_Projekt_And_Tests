import math

def info_om_sirkel(radius):
    areal = math.pi * radius ** 2
    omkrets = 2 * math.pi * radius
    return areal, omkrets

radius = float(input("Skriv inn radius: "))
areal, omkrets = info_om_sirkel(radius)
print(f"Arealet er: {areal}")
print(f"Omkretsen er: {omkrets}")