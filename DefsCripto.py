#cvog==Criptografia de vogal
def cvog(frase):
    frase=frase.replace('a','0')
    frase=frase.replace('A','1')
    frase=frase.replace('e','2')
    frase=frase.replace('E','3')
    frase=frase.replace('i','4')
    frase=frase.replace('I','5')
    frase=frase.replace('o','6')
    frase=frase.replace('O','7')
    frase=frase.replace('u','8')
    frase=frase.replace('U','9')
    return frase
#dcvog== Descriptografia de Vogal
def dcvog(frase):
    frase=frase.replace('0','a')
    frase=frase.replace('1','A')
    frase=frase.replace('2','e')
    frase=frase.replace('3','E')
    frase=frase.replace('4','i')
    frase=frase.replace('5','I')
    frase=frase.replace('6','o')
    frase=frase.replace('7','O')
    frase=frase.replace('8','u')
    frase=frase.replace('9','U')
    return frase