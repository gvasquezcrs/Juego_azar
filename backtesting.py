import json
from collections import Counter
import statistics
import time

# ===================================
# CONFIGURACIÓN
# ===================================

INICIO_TEST = 200

# ===================================
# CARGAR HISTÓRICO
# ===================================

print("📂 Cargando histórico...")

with open("kino_numeros.json", "r", encoding="utf-8") as f:
    sorteos = json.load(f)

print(f"✅ Sorteos cargados: {len(sorteos)}")

# ===================================
# FUNCIÓN RANKING PREDICTIVO
# ===================================

def calcular_ranking(historial):

    # -------------------------------
    # HISTÓRICO COMPLETO
    # -------------------------------

    todos = []

    for sorteo in historial:
        todos.extend(
            sorteo["numeros"]
        )

    freq_hist = Counter(todos)

    # -------------------------------
    # ÚLTIMOS 50
    # -------------------------------

    ultimos_50 = historial[-50:]

    nums_50 = []

    for sorteo in ultimos_50:
        nums_50.extend(
            sorteo["numeros"]
        )

    freq_50 = Counter(nums_50)

    # -------------------------------
    # ÚLTIMOS 20
    # -------------------------------

    ultimos_20 = historial[-20:]

    nums_20 = []

    for sorteo in ultimos_20:
        nums_20.extend(
            sorteo["numeros"]
        )

    freq_20 = Counter(nums_20)

    # -------------------------------
    # SCORE FINAL
    # -------------------------------

    scores = {}

    for numero in range(1, 26):

        historico = freq_hist[numero]
        reciente50 = freq_50[numero]
        reciente20 = freq_20[numero]

        score = (
            historico * 0.25 +
            reciente50 * 0.35 +
            reciente20 * 0.40
        )

        scores[numero] = score

    ranking = sorted(
        scores.items(),
        key=lambda x: x[1],
        reverse=True
    )

    return ranking

# ===================================
# GENERAR JUGADA
# ===================================

def generar_jugada(ranking):

    # tomar los mejores 14 scores
    jugada = [
        numero
        for numero, _ in ranking[:14]
    ]

    jugada.sort()

    return jugada

# ===================================
# BACKTESTING
# ===================================

print("\n🚀 Iniciando backtesting...\n")

inicio = time.time()

aciertos_totales = []

mejor_resultado = 0

conteo_10 = 0
conteo_11 = 0
conteo_12 = 0
conteo_13 = 0
conteo_14 = 0

# ===================================
# LOOP PRINCIPAL
# ===================================

for i in range(INICIO_TEST, len(sorteos)):

    historial = sorteos[:i]

    resultado_real = sorteos[i]["numeros"]

    ranking = calcular_ranking(
        historial
    )

    prediccion = generar_jugada(
        ranking
    )

    aciertos = len(
        set(prediccion)
        &
        set(resultado_real)
    )

    aciertos_totales.append(
        aciertos
    )

    # -------------------------------
    # MEJOR RESULTADO
    # -------------------------------

    if aciertos > mejor_resultado:
        mejor_resultado = aciertos

    # -------------------------------
    # CONTADORES
    # -------------------------------

    if aciertos >= 10:
        conteo_10 += 1

    if aciertos >= 11:
        conteo_11 += 1

    if aciertos >= 12:
        conteo_12 += 1

    if aciertos >= 13:
        conteo_13 += 1

    if aciertos == 14:
        conteo_14 += 1

    # -------------------------------
    # MOSTRAR PROGRESO
    # -------------------------------

    if i % 50 == 0:

        print(
            f"📊 Sorteo {i}"
            f" | Aciertos: {aciertos}"
            f" | Mejor: {mejor_resultado}"
        )

# ===================================
# RESULTADOS FINALES
# ===================================

fin = time.time()

promedio = round(
    statistics.mean(aciertos_totales),
    2
)

print("\n==============================")
print("📊 RESULTADOS FINALES")
print("==============================")

print(f"🎯 Promedio de aciertos: {promedio}")

print(f"🏆 Mejor resultado: {mejor_resultado}")

print("\n🔥 ACIERTOS ALTOS")

print(f"10+ aciertos → {conteo_10}")
print(f"11+ aciertos → {conteo_11}")
print(f"12+ aciertos → {conteo_12}")
print(f"13+ aciertos → {conteo_13}")
print(f"14 aciertos  → {conteo_14}")

print("\n⏱️ Tiempo total")

print(
    f"{round(fin - inicio, 2)} segundos"
)

print("\n==============================")
print("✅ BACKTESTING COMPLETADO")
print("==============================")
