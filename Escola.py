print ('Olá Professor/a')
print ('Vamos calcular as médias dos alunos\n')

disciplina = input('Qual a disciplina em questão?\n')
aluno = input('Qual o aluno/a?\n')

print ('\nDiga as notas de cada unidade do ano letivo')

nota_01 = float(input('\nPrimeira unidade: '))
nota_02 = float(input('Segunda unidade: '))
nota_03 = float(input('Terceira unidade: '))
nota_04 = float(input('Quarta unidade: '))

media = (nota_01+nota_02+nota_03+nota_04)/4

print (f'\nCerto, a média de {aluno} na disciplina {disciplina} é de {media}')


if media < 7:
    print ('O status do ano letivo é REPROVADO')

elif media > 7:
    print ('O status do ano letivo é APROVADO')
    
elif media == 10:
    print ('O status do ano letivo é APROVADO COM EXCELÊNCIA')