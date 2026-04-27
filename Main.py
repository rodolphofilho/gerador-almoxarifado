import pandas as pd
import random
from datetime import datetime, timedelta

num_itens = 1500

categorias = ['Ferragens', 'Cabos', 'EPI', 'Ferramentas', 'Químicos', 'Elétrico', 'Eletrônicos', 'Mecânica']
nomes_base = ['Parafuso', 'Cabo de Aço', 'Luva', 'Chave', 'Graxa', 'Lâmpada', 'Fita', 'Capacete', 'Multímetro', 'Motor', 'Rolamento', 'Broca', 'Martelo']
complementos = ['10mm', '5mm', 'Nitrílica', 'Inglesa', 'Industrial', 'LED 100W', 'Isolante 20m', 'de Segurança', 'Digital', 'Trifásico', 'Esférico', 'Aço Rápido', 'Borracha']

dados = []
data_base = datetime(2026, 1, 1)

for i in range(1, num_itens + 1):
    id_mat = f"MAT{i:04d}"
    nome = f"{random.choice(nomes_base)} {random.choice(complementos)}"
    categoria = random.choice(categorias)
    
    # Lógica de controle de estoque
    est_min = random.randint(5, 50)
    est_max = random.randint(100, 1000)
    qtd_atual = random.randint(est_min, est_max)
    
    # Lógica de datas (Entrada sempre anterior ou igual à Saída)
    data_ent = data_base + timedelta(days=random.randint(0, 100))
    qtd_ent = random.randint(10, 200)
    
    data_sai = data_ent + timedelta(days=random.randint(1, 15))
    qtd_sai = random.randint(1, qtd_atual) if qtd_atual > 0 else 0
    
    # Mapeamento Espacial para o Mapa 3D
    galpao = f"G{random.randint(1, 4)}"
    corredor = f"C{random.randint(1, 20):02d}"
    prateleira = f"P{random.randint(1, 10):02d}"
    nivel = f"N{random.randint(1, 5)}"
    id_loc = f"LOC-{galpao}-{corredor}-{prateleira}-{nivel}"
    
    dados.append([
        id_mat, nome, categoria, qtd_atual, est_min, est_max, 
        data_ent.strftime('%Y-%m-%d'), qtd_ent, data_sai.strftime('%Y-%m-%d'), qtd_sai, 
        id_loc, galpao, corredor, prateleira, nivel
    ])

# Nomenclatura exata das colunas
colunas = [
    'ID_Material', 'Nome_Material', 'Categoria', 'Quantidade_Atual', 
    'Estoque_Minimo', 'Estoque_Maximo', 'Data_Entrada', 'Quantidade_Entrada', 
    'Data_Saida', 'Quantidade_Saida', 'ID_Localizacao', 'Galpao', 
    'Corredor', 'Prateleira', 'Nivel'
]

# Geração do arquivo
df = pd.DataFrame(dados, columns=colunas)
df.to_csv('base_almoxarifado_completa.csv', index=False, encoding='utf-8')

print(f"Sucesso! Arquivo 'base_almoxarifado_completa.csv' gerado com {num_itens} linhas estruturadas.")