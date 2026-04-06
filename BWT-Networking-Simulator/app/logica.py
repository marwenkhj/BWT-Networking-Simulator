def trasformata (s: str): 
    stringa = s + "$"

    lista_spostamentoDollaro = []

    for i in range(len(stringa)):
        primaLettera = stringa[0]
        newString = stringa[1:] + primaLettera
        stringa = newString
        lista_spostamentoDollaro.append(stringa)
    
    lista_spostamentoDollaro.sort()

    ultimaLettera = ""
    for i in range(len(lista_spostamentoDollaro)):
        ultimaLettera = ultimaLettera + lista_spostamentoDollaro[i][-1]
    
    return ultimaLettera