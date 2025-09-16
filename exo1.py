
"""
Objectif: on cherche à manipuler un calendrier 
auteur: Jeronimo Gomez
date: 16/09/2025
"""

def annee_bissextile(annee):
    """
    déterminer si une année est bissextile
   
    on verifie si l'année est un multiple de 400
    transforme l'année en liste
    teste divisibilité par 4 puis les 00
    sortie: TRUE OR FALSE
    
    """
    lettres=str(annee)
    liste=list(lettres)    
    
    
    if annee % 4 == 0 and len(liste) <=2: 
            bissextile=True
    elif annee % 4 == 0 and liste[-1]=="0" and liste[-2]=="0":
        if annee % 400 == 0:
                bissextile=True
        else:
                bissextile=False
    elif annee % 4 == 0 and liste[-1]!="0" or liste[-2]!="0":
            bissextile=True
    else:
            bissextile=False
    
    
    return bissextile




def jours_du_mois(mois,annee):
    """
    objectif:determiner combien de jours il y a dans un mois
    
    verifier que le mois et l'année est valide, 
    verifie si annee bissextile
    attribue un jour
    Sortie:JOURS en Chiffres
    """
    lst_mois = list(range(1,13))
    mois_31 = [ 1, 3, 5, 7, 8, 10,12]
    mois_30 = [ 4, 6, 9,11]
    
    if mois in lst_mois and isinstance(annee,int):
        if mois in mois_31:
            jours=31
        elif mois in mois_30:
            jours=30
        elif mois == 2:
            bissextile=annee_bissextile(annee)
            if bissextile == True:
                jours=29
            else:
                jours=28
    else:
        jours=None
    
    return jours

def date_valide(jour,mois,année):
    """
    objectif:determiner si une date est valide
    
    verifie que les jours sont entre 1 et 31,30,29,28 en fonction du mois
    verifie que le mois soit bien un chiffre entre 0 et 12
    attribuer true ou false en fonction des verifications
    
    """
    lst_mois=list(range(1,13))
    
    if isinstance(jour, int) and isinstance(mois, int) and isinstance(année, int):
        if 0<jour<=jours_du_mois(mois, année) and mois in lst_mois:
            date_valide=True
        else:
            date_valide=False
    else:
        date_valide=False
        
    return date_valide
    

def prog_principal():
    
    """
    objectif: faire les inputs et verifier que les données rentrées sont valides
    puis verifier aue la DATE est valide
    
    on essaye de transformer les inputs en entiers;
    si ca ne marche pas, les donnees ne sont pas valides
    puis on utilise la fonction en dessous pour vérifier que la date soit valide
    """
    
    jour = input("jour(en chiffres):")
    mois = input("mois(en chiffres):")
    année = input("année(en chiffres):")
    
    try:
        jour = int(jour)
        mois = int(mois)
        année = int(année)
        
        validité=date_valide(jour, mois, année)
    except ValueError:
        validité=False
    
    return validité

def affichage(validité):
    """
    objectif: afficher les resultats a l'utilisateur
    
    """
    if validité==True:
        print("votre date est valide")
    else:
        print("votre date n'est pas valide")
    return
    

affichage(prog_principal())

    
    
    