# Listas de entrada dos dados

reagentes = ['Etanol', 'Acetona', 'Etanol', 'Ácido Sulfúrico', 'Benzeno', 'Acetona',
'Etanol', 'Ácido Sulfúrico', 'Metanol', 'Tolueno', 'Etanol', 'Acetona', 'Ácido Acético', 'Etanol', 'Benzeno', 'Ácido Sulfúrico', 'Metanol', 'Ácido Acético',
'Etanol', 'Acetona', 'Tolueno', 'Ácido Sulfúrico', 'Benzeno', 'Etanol', 'Acetona',
'Metanol', 'Ácido Sulfúrico', 'Acetona', 'Ácido Acético', 'Etanol']

lotes = ['2023-ETA-01', '2023-ACE-01', '2023-ETA-01', '2023-SUL-01',
'2023-BEN-01', '2024-ACE-01', '2023-ETA-02', '2024-SUL-01', '2023-MET-01',
'2024-TOL-01', '2023-ETA-01', '2023-ACE-01', '2023-ACA-01', '2023-ETA-02',
'2023-BEN-01', '2023-SUL-01', '2023-MET-01', '2024-ACA-01', '2023-ETA-01',
'2023-ACE-01', '2024-TOL-01', '2024-SUL-01', '2023-BEN-01', '2023-ETA-01',
'2023-ACE-01', '2023-MET-01', '2023-SUL-01', '2024-ACE-01', '2024-ACA-01',
'2023-ETA-02']

purezas = [99.5, 92.0, 99.5, 98.0, 99.9, 98.5, 96.0, 99.0, 99.0, 98.8, 99.5, 92.0, 99.2,
96.0, 99.9, 98.0, 99.0, 95.0, 99.5, 92.0, 98.8, 99.0, 99.9, 99.5, 92.0, 99.0, 98.0, 98.5,
95.0, 96.0]

# Criando um conjunto set para eliminar reagentes duplicados, então adquirir via len quantos reagentes existem a disposição e exibindo tal dado ao usuário
reagentes = set(reagentes)
Quantidade_reagentes = len(reagentes)

print(f"Possuimos {Quantidade_reagentes} reagentes diferentes disponíveis para uso")

# Uso da função zip para criar uma lista ordenada de tuplas, onde cada uma recebe o reagente e seus respectivos lote e pureza

Combinacao = zip(reagentes, lotes, purezas)
lista_geral = list(Combinacao)

# Exibição de lista com melhor visualização para o usuário
print('\n Lista geral dos reagentes e suas especificações\n')
## Loop que utiliza unpacking para atribuir e exibir os dados de cada reagente, com f-strings para melhor formatação e visualização dos dados
for reagentes, lotes, pureza in lista_geral:
    Nome = reagentes
    Lote = lotes
    Valor = pureza
    print(f' Frasco do Lote: {Lote}, Reagente: {Nome}, Pureza: {Valor}%')

# Exibição da lista contendo apenas os códigos dos lotes aprovados na condição mínima de pureza de 98.0%
print('\n Lista final contendo os lotes aprovados')
## Uso de list comprehension para criar uma nova lista contendo apenas os lotes, visando a condicional de maior ou igual
## a 98.0% de pureza, e exibindo tal lista ao usuário
lista_final = [valores[1] for valores in lista_geral if valores[2] >= 98.0 ]
print(f'{lista_final}')