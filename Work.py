# Criando um gráfico com a biblioteca Pandas e Matplotlib
import pandas as pd
import matplotlib.pyplot as plt 
import numpy as np

# Case utilizando um dataset de dados abertos do Prouni de 2020, que contém informações sobre os beneficiários do programa.

 #Carregar os dados do arquivo CSV:

df = pd.read_csv(r"C:\Users\Pichau\OneDrive\Documents\Faculdade\Python\ProuniRelatorioDadosAbertos2020.csv", encoding='latin1', sep=';')

# Eu estava tendo problemas com a codificação do arquivo, então usei 'latin1' para evitar erros de leitura. Além de sep=';' para separar os dados corretamente.
# # Exibir as primeiras linhas do DataFrame
print(df.head())

# Criar 3 gráficos diferentes

# Gráfico de barras
df['REGIAO_BENEFICIARIO'].value_counts().plot(kind='bar', color='black') # contagem de beneficiários por região do Brasil
plt.title('Número de Beneficiários por Região') #nome ou titulo do gráfico
plt.xlabel('Região') #nome do eixo x
plt.ylabel('Número de Beneficiários') 
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig('grafico_barras.png')
plt.show()

# Gráfico de pizza

df['SEXO_BENEFICIARIO'].value_counts().plot(kind='pie', autopct='%1.1f%%', startangle=90, colors=['#ff9999','#66b3ff'])
plt.title('Distribuição de Beneficiários por Sexo')
plt.ylabel('')
plt.tight_layout()
plt.savefig('grafico_pizza.png')
plt.show()

# Gráfico de barras horizontais
df['NOME_CURSO_BOLSA'].value_counts().head(20).plot(kind='barh', color='black') #para mostrar os 20 cursos mais populares e arrumaar a bagunça.
plt.title('Número de Bolsas por Curso')
plt.xlabel('Número de Bolsas')
plt.ylabel('Curso')
plt.tight_layout()
plt.savefig('grafico_barras_horizontais.png')
plt.show()

# Computador sem microfone.

