import pandas as pd
import numpy as np

df_moveis = pd.read_csv('../planilha_moveis.csv')
#print(df_moveis.head())

#Criando uma nova coluna na planilha
#Totalizando o arrecadamento de cada item

df_moveis['Total Vendido (R$)'] = (
    df_moveis['Vendidos'] *
    df_moveis['Preco']
)

#criando um array para organizar os valores da cada produto
array_total_vendido = np.array(df_moveis['Total Vendido (R$)'])

media = np.mean(array_total_vendido)

#Criando variaves para saber a mediana e os valores de menores e maiores representatividades
#Utilizando a array criada
q1 = np.quantile(array_total_vendido, 0.25)
q2 = np.quantile(array_total_vendido, 0.50)
q3 = np.quantile(array_total_vendido, 0.75)

#Printando para uma visualização previa da planilha
print(df_moveis.head())

#Imprimindo primeiro a mediana(Padrão central de vendas)
# 50% dos produtos estão abaixo do valor apresentado
# 50% dos produtos estão acima do valor apresentando
# Tornando assim o nosso valor padrão central de vendas
print(f'\nValor mediano dos produtos vendidos: ')
print(f'R$ {q2:.2f}')
print(f'''50% dos produtos estão abaixo do valor apresentado.
50% dos produtos estão acima do valor apresentando.
Tornando assim o nosso valor padrão central de vendas.''')
print()

# Para os produtos apresentados no primeiros quartil
# 25% dos produtos estão abaixo do valor apresentado
# 75% dos produtos estão acima do valor apresentado
# Tornando os produtos desse grupo os produtos de menor representatividade financeira
print(f'\nProdutos com menor desempenho financeiro: ')
print(f'São considerados produtos com Total Vendidos inferior a: R$ {q1:.2f}')
print(f'''25% dos produtos estão abaixo do valor apresentado.
75% dos produtos estão acima do valor apresentado.
Tornando os produtos desse grupo os produtos de menor representatividade financeira.''')
print()

print(df_moveis[df_moveis['Total Vendido (R$)'] < q1])


# Para os produtos apresentados no terceiro quartil
# 75% dos produtos estão abaixo do valor apresentado
# 25% dos produtos estão acima do valor apresentado
# Tornando os produtos desse grupo os produtos de maior representatividade financeira
print(f'\nProdutos de maior relevância financeira: ')
print(f'São considerados produtos com Total Vendidos superior a: R$ {q3:.2f}')
print(f'''75% dos produtos estão abaixo do valor apresentado.
25% dos produtos estão acima do valor apresentado.
Tornando os produtos desse grupo os produtos de maior representatividade financeira.''')
print()

print(df_moveis[df_moveis['Total Vendido (R$)'] > q3])