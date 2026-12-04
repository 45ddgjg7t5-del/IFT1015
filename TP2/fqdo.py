#Jonathan Audet (20373865)
#fqdo.py

#Module sys permet d'acceder aux arguments de la ligne de commande
import sys

#------------------------------------------------------------

#Verifie qu'on a assez d'arguments lorsqu'on entre la commande
if len(sys.argv) >= 2: 
                                                                             
    #Verifie si l'option -n est presente et ajuste les variables en consequence
    if sys.argv[1] == "-n":                                                          
        show_numbers = True
        
        #Block qui verifie qu'il n'y a pas trop d'arguments entrés
        if len(sys.argv) > 4:
            print("ERREUR: Trop d'arguments")
            print("Usage: python fqdo.py [-n] <motif> <filename>")
            sys.exit(1)
        
        #Verifie qu'on a assez d'arguments et assigne motif et filename aux bons arguments    
        if len(sys.argv) >= 4:
            motif = sys.argv[2]
            filename = sys.argv[3]     
        else:
            print("Usage: python fqdo.py <motif> <filename>")
            sys.exit(1)
    
    #Verifie si l'option -v est presente et affiche la version du programme
    elif sys.argv[1] == "-v":
        
        if len(sys.argv) > 4:
            print("ERREUR: Trop d'arguments")
            print("Usage: python fqdo.py [-n] <motif> <filename>")
            sys.exit(1)
                    
        print("----------------------------------------------------")
        print("FQDO - Find Quick and Dirty Occurrences")
        print("fqdo.py - Version 1.0 par Jonathan Audet (20373865)")
        print("----------------------------------------------------")
        sys.exit(0)
    
    #Verifie si l'option -h est presente et affiche l'aide du programme
    elif sys.argv[1] == "-h":
        
        if len(sys.argv) > 4:
            print("ERREUR: Trop d'arguments")
            print("Usage: python fqdo.py [-n] <motif> <filename>")
            sys.exit(1)
                    
        print("----------------------------------------------------")
        print("FQDO - Find Quick and Dirty Occurrences")
        print("Usage: python fqdo.py <motif> <filename>")
        print("Options:")
        print("  -n : Affiche les numeros de ligne")
        print("  -v : Affiche la version du programme")
        print("  -h : Affiche l'aide du programme")
        print("**les options ne sont pas nécessaires, mais doivent etre placées avant le motif**")
        print("----------------------------------------------------")
        sys.exit(0)
    
    #Verifie si l'option choisie est invalide (commence par - mais n'est pas -n, -v ou -h)
    elif sys.argv[1].startswith("-"):
        print("ERREUR: Option invalide")
        print("Usage: python fqdo.py [-n] <motif> <filename>")
        sys.exit(1)
            
    else:
        
        if len(sys.argv) > 3:
            print("ERREUR: Trop d'arguments")
            print("Usage: python fqdo.py [-n] <motif> <filename>")
            sys.exit(1)
                            
        show_numbers = False
        if len(sys.argv) >= 3:
            motif = sys.argv[1]
            filename = sys.argv[2]     
        else:
            print("Usage: python fqdo.py <motif> <filename>")
            sys.exit(1)

else:
    print("Usage: python fqdo.py <motif> <filename>")
    sys.exit(1)
    
#------------------------------------------------------------

#Verifie si le fichier existe et le lit, sinon affiche un message d'erreur et quitte le programme 
try:
    opened_file = open(filename, "r")
    read_file = opened_file.read()
    opened_file.close()
except FileNotFoundError:
    print(f"ERREUR: Le fichier '{filename}' n'existe pas.")
    sys.exit(1)
    
#-------------------------------------------------------------
#Verifie si motif contient (/), et verifie les caracteres qui suivent pour les ajouter a motif_final, en ignorant les doubles slashes (//)
#Exemple: motif = grou/..pe --> motif_final = grou..pe et si motif = grou//pe --> motif_final = grou/pe

motif_final = ""
position = -1
position_or = -1

#si on doit ignorer le caractere suivant (ex: / ou .), on met skip_next a True et on l'ignore dans le prochain loop de la boucle
skip_next = False

#chaque caractere lui est alloué un index 
for index, char in enumerate(motif):

    
    if skip_next:
        skip_next = False
        continue

    if char == "/":
        
        #verifie que ce n'est pas le dernier caractere du motif
        if index + 1 < len(motif):
            
            #si prochain caractere est un slash, on l'ajoute a motif_final, sinon on ajoute le caractere suivant
            if motif[index + 1] == "/":
                motif_final += "/"
            else:
                motif_final += motif[index + 1]
            skip_next = True
        
        continue
    
    #verifie que ce n'est pas le dernier caractere du motif et si les prochains caracteres sont un operateur (.. ou ,,)
    if index + 1 < len(motif):
        
        if motif[index:index + 2] == "..":
            position = len(motif_final)
            skip_next = True
            continue

        elif motif[index:index + 2] == ",,":
            position_or = len(motif_final)
            skip_next = True
            continue

    motif_final += char  

#si on a trouvé un operateur (.. ou ,,), on divise le motif_final en deux parties (before et after)
if position != -1:
    before = motif_final[:position]
    after = motif_final[position:]
    
if position_or != -1:
    before_or = motif_final[:position_or]
    after_or = motif_final[position_or:]

#-------------------------------------------------------------                                     
#Cherche le motif dans le fichier et affiche les lignes correspondantes, avec ou sans numeros de ligne (-n)

for number, line in enumerate(read_file.splitlines(), 1):
    
    #Verifie d'abord qu'il y a un operateur (,,) valide, et verifie qu'il y ait au moins une des deux partie du motif (before ou after)
    if position_or != -1:
        
        if before_or in line or after_or in line:
            
            if show_numbers:
                print(f"{number}: {line}")
            else:
                print(line)
    
    #Verifie ensuite qu'il y a un operateur (..) valide, et verifie que les deux parties du motif (before et after) soit bien présentes et que before apparaisse avant after
    elif position != -1:
        
        if before in line and after in line and line.index(before) < line.index(after):
            
            if show_numbers:
                print(f"{number}: {line}")
            else:
                print(line)
    
    #Verifie ensuite si le motif final (ne devrait contenir aucun operateur) est dans la ligne 
    else:    
        
        if motif_final in line:
            
            if show_numbers:
                print(f"{number}: {line}")
            else:
                print(line) 
                
#------------------------------------------------------------------
