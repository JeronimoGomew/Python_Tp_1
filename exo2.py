#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Created on Tue Sep 16 11:08:37 2025
@author: jeronimo.gomez-duque
objectif: calculer le montant de l’impôt sur le revenu d’une
personne seule
"""


"""
Objectif: Calculer les impots en fonction du revenu
        chauque fonction calcule les impots totaux d'une tranche spécifiaue
"""

def calcul_tranche2(montant):
    impots = (montant - 10226)* 11/100 
    return impots

def calcul_tranche3(montant):
    impots = (montant - 26071)* 30/100 + calcul_tranche2(26070)
    return impots

def calcul_tranche4(montant):
    impots = (montant -74546 )* 41/100 + calcul_tranche3(74545)
    return impots

def calcul_tranche5(montant):
    impots = (montant - 160336)* 45/100 + calcul_tranche4(160336)
    return impots







def prog_principale():
    """
    Objectif: input et calculer les impots de l'utilisateur
    verifier que l'utilisateur a rentré un nomnbre
    classer les revenus dans une tranche
    calculer les impots selon la tranche
    
    """

    montant=input("rentrez vos revenus" )
    impots=0
    try:
        montant=int(montant)
        
        if montant <= 10225:
            None
        
        elif 10225<montant<=26070:
            impots=calcul_tranche2(montant)
        
        elif 26070<montant<=74545:
            impots=calcul_tranche3(montant)
        
        elif 74547<montant<=160335:
            impots=calcul_tranche4(montant)
        
        elif 160335<montant:
            impots=calcul_tranche5(montant)
            
    except ValueError:
        impots="saisie pas valable"
        
    return impots

def affichage(impots):
    """
    afficher
    """

    print(impots)
    return 0

affichage(prog_principale())
        
    
        