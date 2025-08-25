Questão 1
n1=float(input("Qual foi a nota do seu primeiro bimestre?: "))
n2=float(input("Qual foi a nota do seu segundo bimestre?: "))
n3=float(input("Qual foi a nota do seu terceiro bimestre?: "))
media=(n1+n2+n3)/3
if media <6:
    print(f"Você foi reprovado(a) com média {media}.")
else:
    print(f"Você foi aprovado(a) com média {media}.")

Questão 2
palavra=input("Digite uma palavra qualquer: ")
vogais="aAáÁàÀâÂãÃeEéÉêÊiIíÍoOóÓôÔõÕuUúÚ"
contador=0
for caractere in palavra:
    if caractere in vogais:
        contador+=1
print(f"A palavra {palavra} tem {contador} vogais.")

Questão 3
n=int(input("Digite um número qualquer para calcular seu fatorial: "))
fat = 1
for n in range(n,1,-1):
    fat=fat*n
print(f"O fatorial do número digitado é: {fat}.")