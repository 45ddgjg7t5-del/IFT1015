import sys

if __name__ == "__main__":
    
    numero_ligne = "-n" in sys.argv 

    if numero_ligne:
        motif = sys.argv[2]
        fichier = sys.argv[3]
    else:
        motif = sys.argv[1]
        fichier = sys.argv[2]
    
    
def chercheMotif(motif,ligne):
    morceaux = motif.split("..")
    position = 0
    trouve = True
    
    for morceau in morceaux:
        position_trouvee = ligne.find(morceau, position)
        if position_trouvee > -1:
            position = position_trouvee + len(morceau)
        else:
            trouve = False
            break
    return trouve        

        
        