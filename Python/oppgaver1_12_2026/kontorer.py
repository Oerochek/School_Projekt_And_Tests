def generer_brukernavn_og_epost():
    fornavn = input("Skriv inn fornavn: ")
    eternavn = input("Skriv inn etternavn: ")
    fornavn = fornavn.replace("æ", "ae").replace("ø", "oe").replace("å", "aa")
    eternavn = eternavn.replace("æ", "ae").replace("ø", "oe").replace("å", "aa")

    brukernavn = fornavn[0:3].lower() + eternavn[0:3].lower()
    epost = brukernavn + "@elev.skole.no"
    return brukernavn, epost

brukernavn, epost = generer_brukernavn_og_epost()
print("Brukernavn: " + brukernavn)
print("E-post: " + epost)