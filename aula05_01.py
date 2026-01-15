#importando as bibliotecas
import pandas as pd
import numpy as np

#importando a Bade de dados Titanic
endereco_dados = 'Titanic.csv'

#criando o DataFrame Titanic
df_titanic = pd.read_csv(endereco_dados,sep=';',encoding='iso-8859-1')
df_titanic = df_titanic[['Name','Sex','Age','Fare','Survived']]

#Exibindo o Dataframe Titanic05
print(df_titanic)

#Criando o Array Idade
array_idade = np.array(df_titanic['Age'])

#Criando o Array Passagem
array_passagem = np.array(df_titanic['Fare'])

#Obter as métricas para a idade
menor_idade = np.min(array_idade)
maior_idade = np.max(array_idade)
media_idade = np.mean(array_idade)
mediana_idade = np.median(array_idade)
amplitude_idade = maior_idade - menor_idade
distancia_idade = abs((media_idade - mediana_idade) / mediana_idade) * 100

#Obter as métricas para a passagem
menor_passagem = np.min(array_passagem)
maior_passagem = np.max(array_passagem)
media_passagem = np.mean(array_passagem)
mediana_passagem = np.median(array_passagem)
amplitude_passagem = maior_passagem - menor_passagem
distancia_passagem = abs((media_passagem - mediana_passagem) / mediana_passagem) * 100

#Obter a quantidade de pessoas do sexo masculino e feminino
qtd_masc = df_titanic[df_titanic['Sex'] == 'male'].count()
qtd_fem = df_titanic[df_titanic['Sex'] == 'female'].count()

#Obter a quantidade de sobreviventes
qtd_sobre =df_titanic[df_titanic['Survived'] == 1].count()

#Obter a quantidade de passageiros
qtd_passageiros = np.count_nonzero(array_idade)

#Obter o Percentual de Sobreviventes
percentual_sobre = (qtd_sobre / qtd_passageiros) * 100

#Exibindo as métricas da Idade
print('n---- EXIBINDO AS MÉTRICAS DA IDADE-----')
print(f'A Média das idades é {media_idade}')
print(f'A Mediana das idades é {mediana_idade}')
print(f'A Maior idade é {maior_idade}')
print(f'A Menor idade é {menor_idade}')
print(f'A Amplitude das idades é {amplitude_idade}')

#Exibindo as métricas da Passagem
print('n---- EXIBINDO AS MÉTRICAS DA PASSAGEM-----')
print(f'A Média das passagens é {media_passagem}')
print(f'A Mediana das passagens é {mediana_passagem}')
print(f'A Maior passagem é {maior_passagem}')
print(f'A Menor passagem é {menor_passagem}')
print(f'A Amplitude das passagens é {mediana_passagem}')

