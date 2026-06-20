import json
from collections import Counter
import random

# ===================================
# CARGAR HISTÓRICO
# ===================================

print("📂 Cargando histórico del Kino...")

with open("kino_numeros.json", "r", encoding="utf-8") as f:
    sorteos = json.load(f)

print(f"✅ Sorteos cargados: {len(sorteos)}")

# ===================================
# EXTRAER TODOS LOS NÚMEROS
# ===================================

todos_los_numeros = []

for sorteo in sorteos:

    todos_los_numeros.extend(
        sorteo["numeros"]
    )

# ===================================
# FRECUENCIA HISTÓRICA
# ===================================

frecuencia_total = Counter(
    todos_los_numeros
)

# ===================================
# ÚLTIMOS 50 SORTEOS
# ===================================

ultimos_50 = sorteos[-50:]

numeros_recientes = []

for sorteo in ultimos_50:

    numeros_recientes.extend(
        sorteo["numeros"]
    )

frecuencia_reciente = Counter(
    numeros_recientes
)

# ===================================
# NÚMEROS CALIENTES
# ===================================

print("\n🔥 NÚMEROS CALIENTES")

calientes = frecuencia_reciente.most_common(10)

for numero, veces in calientes:

    print(f"Número {numero} → {veces} veces")

# ===================================
# NÚMEROS FRÍOS
# ===================================

print("\n❄️ NÚMEROS FRÍOS")

todos = list(range(1, 26))

frios = sorted(
    todos,
    key=lambda n: frecuencia_reciente[n]
)

for numero in frios[:10]:

    print(
        f"Número {numero} → "
        f"{frecuencia_reciente[numero]} veces"
    )

# ===================================
# CREAR JUGADA SUGERIDA
# ===================================

# tomar calientes
top_calientes = [
    n for n, _ in calientes[:8]
]

# tomar fríos
top_frios = frios[:8]

# unir
pool = list(
    set(top_calientes + top_frios)
)

# generar combinación
jugada = random.sample(pool, 6)

jugada.sort()

# ===================================
# MOSTRAR JUGADA
# ===================================

print("\n🎯 JUGADA SUGERIDA")

print(
    " - ".join(
        map(str, jugada)
    )
)

# ===================================
# BALANCE ESTADÍSTICO
# ===================================

pares = [
    n for n in jugada
    if n % 2 == 0
]

impares = [
    n for n in jugada
    if n % 2 != 0
]

print("\n📊 BALANCE")

print(f"Pares: {len(pares)}")
print(f"Impares: {len(impares)}")

# ===================================
# TOP HISTÓRICO
# ===================================

print("\n🏆 TOP HISTÓRICO")

top_historico = frecuencia_total.most_common(10)

for numero, veces in top_historico:

    print(
        f"Número {numero} "
        f"→ {veces} veces"
    )

# ===================================
# FINAL
# ===================================

print("\n========================")
print("✅ SUPERPRONOSTICADOR")
print("========================")