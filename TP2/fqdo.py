#Jonathan Audet (20373865)
#fqdo.py

import sys

#Check if the user provided the correct number of arguments
if len(sys.argv) >= 2:
    
    if sys.argv[1] == "-n":
        show_numbers = True 
        if len(sys.argv) >= 4:
            motif = sys.argv[2]
            filename = sys.argv[3]     
        else:
            print("Usage: python fqdo.py <motif> <filename>")
            sys.exit(1)
    
    else:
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

#Open the file and read its contents    
opened_file = open(filename, "r")
read_file = opened_file.read()
opened_file.close()

#Check if the motif contains ".." and split it into two parts if it does
position = motif.find("..")
if position != -1:
    before = motif[:position]
    after = motif[position + 2:]

#Check if the motif contains ",," and split it into two parts if it does    
position_or = motif.find(",,")
if position_or != -1:
    before_or = motif[:position_or]
    after_or = motif[position_or + 2:]

#--------------------------------------------

motif_final = ""
skip_next = False

for index, char in enumerate(motif):

    if skip_next:
        skip_next = False
        continue

    if char == "/":
        
        if index + 1 < len(motif):
            
            if motif[index + 1] == "/":
                motif_final += "/"
            else:
                motif_final += motif[index + 1]
            skip_next = True
        
        continue

    if index + 1 < len(motif):
        
        if motif[index:index + 2] == "..":
            position = index
            skip_next = True
            continue

        elif motif[index:index + 2] == ",,":
            position_or = index
            skip_next = True
            continue

    motif_final += char      
                    
                    
#Search for the motif in the file and print the lines that contain it
for number, line in enumerate(read_file.splitlines(), 1):
    
    if position_or != -1:
        
        if line.find(before_or) >= 0 or line.find(after_or) >= 0:
            
            if show_numbers:
                print(f"{number}: {line}")
            else:
                print(line)
    
    elif position != -1:
        
        if line.find(before) >= 0 and line.find(after) >= 0 and line.find(before) < line.find(after):
            
            if show_numbers:
                print(f"{number}: {line}")
            else:
                print(line)
    
    else:    
        
        if motif_final in line:
            
            if show_numbers:
                print(f"{number}: {line}")
            else:
                print(line) 