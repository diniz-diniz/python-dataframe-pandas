data = [
    {"id":1, "nome": "Maria", "salario": 4500.03},
    {"id":2, "nome": "José", "salario": 6500.05},
    {"id":3, "nome": "Antonio", "salario": 3409.98},
    {"id":4, "nome": "Ana", "salario": 5093.34},
    {"id":5, "nome": "Mariana", "salario": 3458.54},
    {"id":6, "nome": "Ana", "salario": 10932.59},
]
##Qual o valor do salário médio?

import pandas as pd

df = pd.DataFrame(data)

media = df['salario'].mean()
print(f"Salário Médio: R${media:.2f}")




##Qual a quantidade de linhas do DataFrame
import pandas as pd

df = pd.DataFrame(data)

qtde = df.shape[0]
print(f"Quantidade de linhas: {qtde}")



##Qual a quantidade de colunas do DataFrame
import pandas as pd

df = pd.DataFrame(data)

qtde = df.shape[1]
print(f"Quantidade de colunas: {qtde}")



###Calcule as principais estatísticas descritivas do salário: mínimo, 1o quartil, média, mediana, 3o quartíl, máximo e desvio padrão.
import pandas as pd

df = pd.DataFrame(data)

estatisticas = df['salario'].describe().round(2)
print(f"Principais estatísticas:\n{estatisticas}")
































