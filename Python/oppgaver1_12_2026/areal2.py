def areal(liste):
    lengde = liste[0]
    bredde = liste[1]
    areal = lengde * bredde
    return areal

liste = [float(input("Skriv inn lengden: ")), float(input("Skriv inn bredden: "))]
print(f"Arealet er: {areal(liste)}")