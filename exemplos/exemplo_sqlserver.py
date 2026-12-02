"""
Exemplo: ler dados do SQL Server com pandas + SQLAlchemy e gerar um gráfico.
Somente leitura (SELECT): não altera nada no banco.

Configure a conexão por variáveis de ambiente (assim nada sensível fica no código):

    $env:SQL_SERVIDOR = "meu-servidor\instancia"
    $env:SQL_BANCO    = "MeuBanco"
    $env:SQL_USUARIO  = "meu_usuario"     # deixe vazio para usar autenticação do Windows

A senha é pedida na hora (não fica salva).
"""
import os
from getpass import getpass
from urllib.parse import quote_plus

import matplotlib.pyplot as plt
import pandas as pd
from sqlalchemy import create_engine, text

SERVIDOR = os.environ.get("SQL_SERVIDOR", "localhost")
BANCO = os.environ.get("SQL_BANCO", "master")
USUARIO = os.environ.get("SQL_USUARIO", "")

conn_str = (
    "DRIVER={ODBC Driver 18 for SQL Server};"
    f"SERVER={SERVIDOR};DATABASE={BANCO};TrustServerCertificate=yes;"
)
if USUARIO:
    conn_str += f"UID={USUARIO};PWD={getpass('Senha SQL: ')};"
else:
    conn_str += "Trusted_Connection=yes;"

engine = create_engine("mssql+pyodbc:///?odbc_connect=" + quote_plus(conn_str))

# Consulta: as 15 maiores tabelas do banco (em número de linhas)
sql = text("""
    SELECT TOP 15
        s.name + '.' + t.name AS tabela,
        SUM(p.rows)           AS linhas
    FROM sys.tables t
    JOIN sys.schemas s    ON s.schema_id = t.schema_id
    JOIN sys.partitions p ON p.object_id = t.object_id AND p.index_id IN (0, 1)
    GROUP BY s.name, t.name
    ORDER BY linhas DESC
""")

with engine.connect() as conn:
    df = pd.read_sql(sql, conn)

print(df.to_string(index=False))

# Gráfico de barras horizontais (escala log: tabelas muito grandes não "achatam" as outras)
ax = df.sort_values("linhas").plot.barh(x="tabela", y="linhas", legend=False, figsize=(9, 6), logx=True)
ax.set_title(f"Maiores tabelas - {BANCO}")
ax.set_xlabel("Linhas")
ax.set_ylabel("")
plt.tight_layout()
arquivo = os.path.join(os.path.dirname(os.path.abspath(__file__)), "grafico_tabelas.png")
plt.savefig(arquivo, dpi=120)
print("\nGráfico salvo em:", arquivo)
