#Jonathan Audet (20373865)
#fqdo.py

import sys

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
    
opened_file = open(filename, "r")
read_file = opened_file.read()
opened_file.close()

for number, line in enumerate(read_file.splitlines(), 1):
    if motif in line:
        if show_numbers:
            print(f"{number}: {line}")
        else:
            print(line)
        

    
        
