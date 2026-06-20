import requests
from bs4 import BeautifulSoup
from datetime import date, timedelta
import json
import time

# ===================================
# CONFIGURACIÓN
# ===================================

FECHA_INICIO = date(2019, 1, 1)
FECHA_FIN = date(2026, 5, 10)

# miércoles=2 viernes=4 domingo=6
DIAS_SORTEO = [2, 4, 6]

HEADERS = {
    "User-Agent": "Mozilla/5.0"
}

# ===================================
# EXTRAER NÚMEROS DEL KINO
# ===================================

def extraer_kino(fecha):

    url = f"https://www.nacionalloteria.com/chile/kino.php?del-dia={fecha}"

    try:

        response = requests.get(
            url,
            headers=HEADERS,
            timeout=15
        )

        if response.status_code != 200:

            print(f"❌ Error HTTP {response.status_code}")
            return None

        soup = BeautifulSoup(response.text, "html.parser")

        spans = soup.find_all("span")

        numeros = []

        capturar = False

        for span in spans:

            texto = span.get_text(strip=True)

            # ===================================
            # DETECTAR EL ENCABEZADO DEL KINO
            # ===================================

            if "Kino" in texto and "-" in texto:

                capturar = True
                continue

            # ===================================
            # CAPTURAR NÚMEROS
            # ===================================

            if capturar:

                if texto.isdigit():

                    numero = int(texto)

                    if 1 <= numero <= 25:

                        numeros.append(numero)

                        # detener exactamente en 14
                        if len(numeros) == 14:
                            break

        # ===================================
        # VALIDAR
        # ===================================

        if len(numeros) == 14:

            print(f"✅ {fecha} -> {numeros}")

            return {
                "fecha": str(fecha),
                "numeros": numeros
            }

        print(f"⚠️ No se encontraron 14 números en {fecha}")

    except Exception as e:

        print(f"❌ Error en {fecha}: {e}")

    return None

# ===================================
# RECORRER HISTÓRICO
# ===================================

resultados = []

fecha_actual = FECHA_INICIO

while fecha_actual <= FECHA_FIN:

    if fecha_actual.weekday() in DIAS_SORTEO:

        print(f"\n📅 Procesando {fecha_actual}")

        resultado = extraer_kino(fecha_actual)

        if resultado:

            resultados.append(resultado)

        # pausa para evitar bloqueos
        time.sleep(0.5)

    fecha_actual += timedelta(days=1)

# ===================================
# GUARDAR JSON
# ===================================

with open(
    "kino_numeros.json",
    "w",
    encoding="utf-8"
) as archivo:

    json.dump(
        resultados,
        archivo,
        ensure_ascii=False,
        indent=2
    )

# ===================================
# FINAL
# ===================================

print("\n============================")
print("✅ HISTÓRICO COMPLETADO")
print("============================")
print(f"📦 Sorteos guardados: {len(resultados)}")
print("📄 Archivo: kino_numeros.json")
print("============================")