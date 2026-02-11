#!/usr/bin/python3

# Usage python3 crypt_auto_mono.py file
# Where file contains the ciphertext
# It is recommended to write a few functions for this exercise
import sys
sys.stdout.reconfigure(encoding='utf-8')
import math
import random

ciphertext = ""
ciphertext_eval = 0
encryption_key = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
plaintext = ""
plaintext_eval = 0
decryption_key = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
iter = 0

if(len(sys.argv) < 2):
    print("il faut un fichier comme argument")
    exit(1)

with open(sys.argv[1], 'r') as fs:
    # On enlève les retours à la ligne impérativement
    ciphertext = fs.read().replace('\n', '').replace('\r', '')

dico_tetra = {}
with open("./nb_tetra_fr.csv",'r') as f:
    for line in f:
        part = line.split(";")
        dico_tetra[part[0]] = float(part[1])

def score(texte):
    e = 0
    for i in range(0,len(texte)-3):
        tetragramme = texte[i:i+4]
        if tetragramme in dico_tetra:
            e += math.log(dico_tetra[tetragramme])
        else:
            e += math.log(0.001)
    
    return e

def dechiffrement(texte,clef):
    alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    res = ""
    for i in texte:
        index = clef.index(i)
        res += alphabet[index]
    return res

def echange_pos(clef):
    newC = list(clef)
    i = random.randint(0,len(newC)-1)
    j = random.randint(0,len(newC)-1)
    while (j == i):
        j = random.randint(0,len(newC)-1)
    tmp = newC[i]
    newC[i] = newC[j]
    newC[j] = tmp
    return "".join(newC)

iter_max = 3000
ciphertext_eval = score(ciphertext)
plaintext_eval = ciphertext_eval
plaintext = dechiffrement(ciphertext,decryption_key)

for i in range(iter_max):
    current_key = echange_pos(decryption_key)
    current_text = dechiffrement(ciphertext,current_key)
    current_score = score(current_text)
    if current_score >= plaintext_eval:
        plaintext_eval = current_score
        plaintext = current_text
        decryption_key = current_key
    
    iter += 1
encryption_key = decryption_key
alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
dec_list = [''] * 26

for char in encryption_key:
   
    index = alphabet.index(char)
    dec_list[index] = alphabet[encryption_key.index(char)]

decryption_key = "".join(dec_list)

   
        
    
# Do not modify these lines except for variable names
print ("texte chiffré\n" + ciphertext)
print ("évaluation " + str(ciphertext_eval))
print ("\nAprès " + str(iter) + " itérations, texte déchiffré\n" + plaintext)
print ("substitution appliquée au texte fourni " + encryption_key)
print ("clef " + decryption_key)
print ("évaluation " + str(plaintext_eval))
