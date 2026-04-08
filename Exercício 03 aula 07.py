#Escreva um programa que calcule e imprima o valor de S para os N primeiros termos, onde N é fornecido pelo usuário S + 2 + 5 + 8 + ⋯ ∗ N - 1
n=int(input('coloque um valor para o N'))
a=2
b=3
soma=0
i=1
while i<=n:
    soma=soma+a
    soma2=a+b
    a=b
    b=soma2
    i+=1
print('o valor final do S sera de:',soma*(n-1))
