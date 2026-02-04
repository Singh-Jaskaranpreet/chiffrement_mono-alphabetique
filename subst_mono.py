#!/usr/bin/python3

# Usage: python3 subst_mono.py clef c/d phrase
# Returns the result without additional text
import sys


if(len(sys.argv) < 4):
	print("Il faut une clé de chiffrement/dechiffrement le mode et une phrase à chiffrer")
	exit(1)
	
if (not isinstance(sys.argv[1],str) and len(sys.argv[1]) < 26):
	print("La clé doit être un alphabet")
	exit(1)
	
alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
clef = sys.argv[1]
texte = ""

for c in sys.argv[3]:
	if(sys.argv[2] == 'c'):
		index = alphabet.index(c)
		texte += clef[index]
	else:
		index = clef.index(c)
		texte += alphabet[index]
		
print(texte)
		
	