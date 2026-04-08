#Uma empresa produz três tipos de peças mecânicas: parafusos, porcas e arruelas. Têm-se os preços unitários de cada tipo de peça e sabe-se que sobre estes preços incidem
#descontos de 10% para porcas, 20% para parafusos e 30% para arruelas. Escreva um algoritmo que calcule o valor total da compra de um cliente. Deve ser mostrado o nome
#do cliente. O número de cada tipo de peça que o mesmo comprou, o total de desconto e o total a pagar pela compra
nome=input('qual seu nome?: ')
porcas=float(input('quantas porcas voce quer comprar?'))
parafusos=float(input('quantos parafusos voce quer comprar?'))
arruelas=float(input('quantas arruelas voce quer comprar?'))
porcasd=porcas*0.10
parafusosd=parafusos*0.20
arruelasd=arruelas*0.30
valorfinal=(porcas+arruelas+parafusos)-(porcasd+arruelasd+parafusosd)
print('senhor',nome)
print('voce comprou',porcas, 'porcas', parafusos, 'parafusos e', arruelas, 'arruelas')
print('sua compra total deu', porcas+parafusos+arruelas)
print('os descontos são de', arruelasd+parafusosd+porcasd)
print('O VALOR FINAL É DE:',valorfinal)