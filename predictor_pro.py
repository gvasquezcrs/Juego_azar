import json
from collections import Counter
import random

# ===================================
# CARGAR DATOS
# ===================================

print("📂 Cargando histórico...")

with open("kino_numeros.json", "r", encoding="utf-8") as f:
    sorteos = json.load(f)

print(f"✅ Sorteos cargados: {len(sorteos)}")

# ===================================
# HISTÓRICO COMPLETO
# ===================================

todos = []

for sorteo in sorteos:

    todos.extend(
        sorteo["numeros"]
    )

frecuencia_historica = Counter(
    todos
)

# ===================================
# ÚLTIMOS 50 SORTEOS
# ===================================

ultimos_50 = sorteos[-50:]

nums_50 = []

for sorteo in ultimos_50:

    nums_50.extend(
        sorteo["numeros"]
    )

frecuencia_50 = Counter(
    nums_50
)

# ===================================
# ÚLTIMOS 20 SORTEOS
# ===================================

ultimos_20 = sorteos[-20:]

nums_20 = []

for sorteo in ultimos_20:

    nums_20.extend(
        sorteo["numeros"]
    )

frecuencia_20 = Counter(
    nums_20
)

# ===================================
# AUSENCIA RECIENTE
# ===================================

ausencia = {}

for numero in range(1, 26):

    ausencia[numero] = 0

    for sorteo in reversed(sorteos):

        if numero in sorteo["numeros"]:
            break

        ausencia[numero] += 1

# ===================================
# NORMALIZAR
# ===================================

def normalizar(valor, maximo):

    if maximo == 0:
        return 0

    return valor / maximo

# ===================================
# CALCULAR SCORES
# ===================================

scores = {}

max_hist = max(
    frecuencia_historica.values()
)

max_50 = max(
    frecuencia_50.values()
)

max_20 = max(
    frecuencia_20.values()
)

max_aus = max(
    ausencia.values()
)

for numero in range(1, 26):

    score_hist = normalizar(
        frecuencia_historica[numero],
        max_hist
    )

    score_50 = normalizar(
        frecuencia_50[numero],
        max_50
    )

    score_20 = normalizar(
        frecuencia_20[numero],
        max_20
    )

    score_aus = normalizar(
        ausencia[numero],
        max_aus
    )

    # ===================================
    # SCORE FINAL
    # ===================================

    score_total = (
        score_hist * 0.25 +
        score_50 * 0.35 +
        score_20 * 0.25 +
        score_aus * 0.15
    )

    scores[numero] = round(
        score_total * 100,
        2
    )

# ===================================
# RANKING
# ===================================

ranking = sorted(
    scores.items(),
    key=lambda x: x[1],
    reverse=True
)

# ===================================
# MOSTRAR RANKING
# ===================================

print("\n🏆 RANKING PREDICTIVO\n")

for numero, score in ranking:

    print(
        f"Número {numero} "
        f"→ Score {score}"
    )

# ===================================
# GENERAR JUGADA DE 14 NÚMEROS
# ===================================

# usar mejores 20 números
top_numeros = [
    numero
    for numero, _ in ranking[:20]
]

jugada_final = []

while True:

    jugada = random.sample(
        top_numeros,
        14
    )

    jugada.sort()

    # ==========================
    # PARES / IMPARES
    # ==========================

    pares = len([
        n for n in jugada
        if n % 2 == 0
    ])

    impares = len([
        n for n in jugada
        if n % 2 != 0
    ])

    # ==========================
    # FILTRO DE BALANCE
    # ==========================

    if pares >= 5 and impares >= 5:

        # ==========================
        # EVITAR MUCHOS CONSECUTIVOS
        # ==========================

        consecutivos = 0

        for i in range(
            len(jugada) - 1
        ):

            if jugada[i] + 1 == jugada[i + 1]:

                consecutivos += 1

        if consecutivos <= 4:

            jugada_final = jugada
            break

# ===================================
# MOSTRAR JUGADA
# ===================================

print("\n🎯 JUGADA PREDICTIVA (14 NÚMEROS)\n")

print(
    " - ".join(
        map(str, jugada_final)
    )
)

# ===================================
# BALANCE
# ===================================

pares = [
    n for n in jugada_final
    if n % 2 == 0
]

impares = [
    n for n in jugada_final
    if n % 2 != 0
]

print("\n📊 BALANCE")

print(f"Pares: {len(pares)}")
print(f"Impares: {len(impares)}")

# ===================================
# MÁS AUSENTES
# ===================================

ausentes = sorted(
    ausencia.items(),
    key=lambda x: x[1],
    reverse=True
)

print("\n⏳ MÁS AUSENTES\n")

for numero, veces in ausentes[:10]:

    print(
        f"Número {numero} "
        f"→ ausente {veces} sorteos"
    )

# ===================================
# FINAL
# ===================================

print("\n============================")
print("✅ PREDICTOR PRO")
print("============================")
