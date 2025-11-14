from DefsCripto import cvog,dcvog
#Criptografia de vogal minus para numero par e maius para impar

decisao=input("Voce quer criptografar ou descriptografar(Responda com C ou D)? ")
if decisao=='C':
    frase=input("Digite sua frase/palavra: ")
    frase=cvog(frase)
    print("Sua nova frase/palavra é:", frase)
elif decisao=='D':
    frase=input("Digite sua frase/palavra criptografada: ")
    frase=dcvog(frase)
    print("Sua frase/palavra original é:", frase)
    