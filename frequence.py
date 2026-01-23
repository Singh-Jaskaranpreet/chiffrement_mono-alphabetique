#!/usr/bin/python3

# Usage: python3 frequence.py fichier_texte


alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
Occurrences = {}
length = 0



# Print the frequences
for c in alphabet:
	if c in Occurrences:
		print (c, Occurrences[c] / length)
	else:
		print (c, 0.0)


