#!/usr/bin/python3

# Usage: python3 frequence.py fichier_texte
import sys 

if(len(sys.argv) < 2):
	print("Il faut un fichier")
	exit(1)

name = sys.argv[1]

with open(name,"r") as f:
	text=f.read() #une chaine de charaterce
print(text)



alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
Occurrences = {}
length = 0

for c in text:
	length+=1
	if c in Occurrences:
		Occurrences[c] += 1
	else:
		Occurrences[c] = 1



# Print the frequences
for c in alphabet:
	if c in Occurrences:
		print (c, Occurrences[c] / length)
	else:
		print (c, 0.0)


