import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# =========================
# 1. Conexão e criação da tabela + inserção de dados
# =========================
conexao = sqlite3.connect('dados_vendas.db')
cursor = conexao.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS vendas1 (
    id_venda INTEGER PRIMARY KEY AUTOINCREMENT,
    data_venda DATE,
    produto TEXT,
    categoria TEXT,
    valor_venda REAL
)
''')

cursor.execute('''
INSERT INTO vendas1 (data_venda, produto, categoria, valor_venda) VALUES
('2023-01-01', 'Produto A', 'Eletrônicos', 1500.00),
('2023-01-05', 'Produto B', 'Roupas', 350.00),
('2023-02-10', 'Produto C', 'Eletrônicos', 1200.00),
('2023-03-15', 'Produto D', 'Livros', 200.00),
('2023-03-20', 'Produto E', 'Eletrônicos', 800.00),
('2023-04-02', 'Produto F', 'Roupas', 400.00),
('2023-05-05', 'Produto G', 'Livros', 150.00),
('2023-06-10', 'Produto H', 'Eletrônicos', 1000.00),
('2023-07-20', 'Produto I', 'Roupas', 600.00),
('2023-08-25', 'Produto J', 'Eletrônicos', 700.00),
('2023-09-30', 'Produto K', 'Livros', 300.00),
('2023-10-05', 'Produto L', 'Roupas', 450.00),
('2023-11-15', 'Produto M', 'Eletrônicos', 900.00),
('2023-12-20', 'Produto N', 'Livros', 250.00);
''')

conexao.commit()

# =========================
# 2. Carregar no Pandas e preparar
# =========================
df_vendas = pd.read_sql_query("SELECT * FROM vendas1", conexao)
df_vendas['data_venda'] = pd.to_datetime(df_vendas['data_venda'])
df_vendas['mes'] = df_vendas['data_venda'].dt.month
df_vendas['ano'] = df_vendas['data_venda'].dt.year

print("\nVisão geral dos dados:")
print(df_vendas.head())

# =========================
# 3. Análises
# =========================
vendas_categoria = df_vendas.groupby('categoria')['valor_venda'].sum()
vendas_mes = df_vendas.groupby('mes')['valor_venda'].sum()
ticket_medio = df_vendas.groupby('categoria')['valor_venda'].mean()

print("\nTotal de vendas por categoria:")
print(vendas_categoria)
print("\nTotal de vendas por mês:")
print(vendas_mes)
print("\nTicket médio por categoria:")
print(ticket_medio)

# =========================
# 4. Visualizações
# =========================
plt.figure(figsize=(6,4))
sns.barplot(x=vendas_categoria.index, y=vendas_categoria.values)
plt.title('Total de Vendas por Categoria')
plt.xlabel('Categoria')
plt.ylabel('Valor Total (R$)')
plt.tight_layout()
plt.show()

plt.figure(figsize=(8,4))
sns.lineplot(x=vendas_mes.index, y=vendas_mes.values, marker='o')
plt.title('Vendas Mensais em 2023')
plt.xlabel('Mês')
plt.ylabel('Valor Total (R$)')
plt.xticks(range(1,13))
plt.tight_layout()
plt.show()

# Fechar a conexão
conexao.close()
