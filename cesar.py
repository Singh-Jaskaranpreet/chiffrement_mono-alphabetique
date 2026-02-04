#!/usr/bin/python3

# Usage: python3 cesar.py clef c/d phrase
# Returns the result without additional text
import sys


if(len(sys.argv) < 4):
	print("Il faut une clé de chiffrement/dechiffrement le mode et une phrase à chiffrer")
	exit(1)
	
if(not ord('A') <= ord(sys.argv[1]) <= ord('Z')):
	print("Il faut que la clé soit une Lettre Majuscule")
	exit(1)

decalage = ord(sys.argv[1])
if(sys.argv[2] == 'd'):
	decalage = -decalage


texte = sys.argv[3]
#print(texte)

texte_chiff = ""
base = ord('A')

for c in texte:
	char = (ord(c) + decalage) % 26 + base
	texte_chiff += chr(char)
	
print(texte_chiff)
	

