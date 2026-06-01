#pip install sqlalchemy
#pip install pymysql

from sqlalchemy import create_engine
import pandas as pd

host = 'localhost' #ou '127.0.0.1
user = 'root'
password = ''
database = 'bd_mod02_aula03'

#URL de conexão
engine = create_engine(
    f'mysql+pymysql://{user}:{password}@{host}/{database}'
)

query1 = '''
    SELECT *
    FROM cadastro_produtos
    WHERE `Custo Unitario` > 200;
'''
query2 = '''
    SELECT * FROM cadastro_produtos
    WHERE marca = 'hashtag'
     AND `preço unitario` < 25;
'''

# Recebendo os dados
df_produtos = pd.read_sql(query2, engine)

print(df_produtos)