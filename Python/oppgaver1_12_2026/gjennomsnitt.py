def gjennomsnitt(tall_liste):
    if len(tall_liste) == 0:
        return 0
    else:
        return sum(tall_liste) / len(tall_liste)

tall_liste = [float(x) for x in input("Skriv inn tallene, separert med mellomrom: ").split()]
print(f"Gjennomsnittet er: {gjennomsnitt(tall_liste)}")