def areal(lengde, bredde):
    areal = lengde * bredde
    return areal

lengde = float(input("Skriv inn lengden: "))
bredde = float(input("Skriv inn bredden: "))
print(f"Arealet er: {areal(lengde, bredde)}")