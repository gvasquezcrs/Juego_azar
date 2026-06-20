import json
from collections import Counter
import matplotlib.pyplot as plt
import pandas as pd

# =========================
# CARGAR JSON
# =========================

print("📂 Cargando archivo JSON...")

with open("kino_numeros.json", "r", encoding="utf-8") as f:
    sorteos = json.load(f)

print(f"✅ Sorteos cargados: {len(sorteos)}")

# =========================
# EXTRAER NÚMEROS
# =========================

todos_los_numeros = []

for sorteo in sorteos:

    numeros = sorteo["numeros"]

    todos_los_numeros.extend(numeros)

# =========================
# CONTAR FRECUENCIAS
# =========================

frecuencia = Counter(todos_los_numeros)

# =========================
# CREAR DATAFRAME
# =========================

df = pd.DataFrame({
    "Numero": list(frecuencia.keys()),
    "Frecuencia": list(frecuencia.values())
})

# ordenar por número
df = df.sort_values("Numero")

# =========================
# MOSTRAR TABLA
# =========================

print("\n📊 FRECUENCIA HISTÓRICA\n")

print(df)

# =========================
# TOP 10
# =========================

top10 = df.sort_values(
    "Frecuencia",
    ascending=False
).head(10)

print("\n🔥 TOP 10 MÁS FRECUENTES\n")

print(top10)

# =========================
# GRÁFICO
# =========================

plt.figure(figsize=(14, 6))

plt.bar(
    df["Numero"],
    df["Frecuencia"]
)

plt.xlabel("Número")
plt.ylabel("Frecuencia")
plt.title("Frecuencia Histórica - Kino Chile")

plt.xticks(range(1, 26))

plt.grid(True)

plt.show()