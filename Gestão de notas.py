#cria a lista de notas
lista_nota = []

#índice para saber quantas notas serão calculadas
quantidade_notas = int(input("Quantas notas serão calculadas? "))

#ciclo para seguir o parâmetro anterior e coletas as notas
while quantidade_notas > 0:

    nota_aluno = float(input("Insira a nota: "))
    lista_nota.append(nota_aluno)
    quantidade_notas = quantidade_notas - 1

#cálculo da média
def media_final(lista_nota):
    total_nota = sum(lista_nota)
    media_nota = total_nota / len(lista_nota)

    return media_nota

#arredonda a nota
media_nota = media_final(lista_nota)
arrendonda_nota = lambda media_nota: round(media_nota,2)
media_arredondada = arrendonda_nota(media_nota)

print("Sua média final é: ", media_arredondada)

#resultado da aprovação
if media_arredondada >= 7:
    print("Você foi aprovado! Parabéns!")

else:
    print("Você não atingiu a nota suficiente. Foi reprovado.")