dicoFilm = {"Film 1": "Exemplefilm1",
            "Film 2": "Exemplefilm2",
            "Film 3": "Exemplefilm3"}

Film1 = [0,0,0,0,0]
Film2 = [0,0,0,0,0]
Film3 = [0,0,0,0,0]

PlaceFilm = [5,5,5]

def Cinema():
    if PlaceFilm[0] == 1:
        print("Une seule place restante pour Exemplefilm1 !")

    if PlaceFilm[1] == 1:
        print("Une seule place restante pour Exemplefilm2 !")

    if PlaceFilm[2] == 1:
        print("Une seule place restante pour Exemplefilm3 !")

    print("À quelle fonctionnalité souhaitez vous accéder ?\n1: Consulter les films disponibles\n2: Réserver un billet\n3: Annuler un billet\n4: Quitter")
    choix = int(input())
    match choix:
        case 1:
            return consultation()
        case 2:
            return reservation()
        case 3:
            return annulation()
        case 4:
            print("Merci d'avoir utilisé nos services.")
            return None
        case _:
            print("Erreur de saisie.")
            return Cinema()
        
def consultation():
    print("Voici la liste des films disponibles:")
    print(dicoFilm["Film 1"])
    print(dicoFilm["Film 2"])
    print(dicoFilm["Film 3"])
    print("Entrez une valeur pour continuer.")
    input()
    print("\n")
    return Cinema()

def verif_place(Film):
    if Film[0] == 0:
        res1 = "est libre"
    else:
        res1 = "n'est pas libre"
    
    if Film[1] == 0:
        res2 = "est libre"
    else:
        res2 = "n'est pas libre"

    if Film[2] == 0:
        res3 = "est libre"
    else:
        res3 = "n'est pas libre"

    if Film[3] == 0:
        res4 = "est libre"
    else:
        res4 = "n'est pas libre"

    if Film[4] == 0:
        res5 = "est libre."
    else:
        res5 = "n'est pas libre."
    print("Le siège A",res1,", le siège B",res2,", le siège C",res3,", le siège D",res4,", et le siège E",res5)
    return None

def gestion(Letter,Film,Nb,action):
    if action == 1:
        Place = 0
        match Letter:
            case "B":
                Place = 1
            case "C":
                Place = 2
            case "D":
                Place = 3
            case "E":
                Place = 4
        if Nb[Place] == 0:
            Nb[Place] = 1
            print("Réservation effectuée.\n")
            PlaceFilm[Film] = PlaceFilm[Film] - 1
            return Cinema()
        else:
            print("Place non disponible.")
            return Cinema()
    else:
        Place = 0
        match Letter:
            case "B":
                Place = 1
            case "C":
                Place = 2
            case "D":
                Place = 3
            case "E":
                Place = 4
        if Nb[Place] == 1:
            Nb[Place] = 0
            print("Réservation annulée.\n")
            PlaceFilm[Film] = PlaceFilm[Film] + 1
            return Cinema()
        else:
            print("Place non réservée.\n")
            return Cinema()

def reservation():
    if PlaceFilm == [0,0,0]:
        print("Plus de réservations disponibles, veuillez nous excuser pour la gêne occasionnée.\n")
        return Cinema()
    
    print("Entrez le titre du film souhaité:")

    Choix1 = str(input())
    match Choix1:
        case "Exemplefilm1":
            if PlaceFilm[0] != 0:
                verif_place(Film1)
                print("Quel siège souhaitez vous réserver ?:")
                while 1:
                    Choix2 = str(input())
                    gestion(Choix2,0,Film1,1)

        case "Exemplefilm2":
            if PlaceFilm[1] != 0:
                verif_place(Film2)
                print("Quel siège souhaitez vous réserver ?:")
                while 1:
                    Choix2 = str(input())
                    gestion(Choix2,1,Film2,1)
            
        case "Exemplefilm3":
            if PlaceFilm[2] != 0:
                verif_place(Film3)
                print("Quel siège souhaitez vous réserver ?:")
                while 1:
                    Choix2 = str(input())
                    gestion(Choix2,2,Film3,1)

def annulation():
    if PlaceFilm == [5,5,5]:
        print("Aucune place n'a était réservée.\n")
        return Cinema()

    print("Entrez le titre du film dont vous voulez annuler une réservation:")

    Choix1 = str(input())
    match Choix1:
        case "Exemplefilm1":
            if PlaceFilm[0] < 5:
                verif_place(Film1)
                print("Quel siège souhaitez vous annuler ?:")
                while 1:
                    Choix2 = str(input())
                    gestion(Choix2,0,Film1,0)

        case "Exemplefilm2":
            if PlaceFilm[1] != 0:
                verif_place(Film2)
                print("Quel siège souhaitez vous annuler ?:")
                while 1:
                    Choix2 = str(input())
                    gestion(Choix2,1,Film2,0)
            
        case "Exemplefilm3":
            if PlaceFilm[2] != 0:
                verif_place(Film3)
                print("Quel siège souhaitez vous annuler ?:")
                while 1:
                    Choix2 = str(input())
                    gestion(Choix2,2,Film3,0)
        
Cinema()