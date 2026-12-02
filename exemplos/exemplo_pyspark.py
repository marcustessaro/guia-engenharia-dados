import os
import sys

# No Windows, o Spark precisa saber qual Python usar nos "workers"
os.environ["PYSPARK_PYTHON"] = sys.executable
os.environ["PYSPARK_DRIVER_PYTHON"] = sys.executable

from pyspark.sql import SparkSession
from pyspark.sql import functions as F

spark = (
    SparkSession.builder
    .appName("teste")
    .master("local[*]")          # roda local, usando todos os núcleos
    .getOrCreate()
)
spark.sparkContext.setLogLevel("ERROR")

dados = [
    ("2026-11", "Manutenção", 1200.0),
    ("2026-11", "Energia",    3400.0),
    ("2026-12", "Manutenção",  800.0),
    ("2026-12", "Energia",    3650.0),
    ("2026-12", "Pessoal",    9100.0),
]
df = spark.createDataFrame(dados, ["mes", "categoria", "valor"])

print("Spark versão:", spark.version)
df.show()

(df.groupBy("mes")
   .agg(F.sum("valor").alias("total"), F.count("*").alias("lancamentos"))
   .orderBy("mes")
   .show())

spark.stop()
