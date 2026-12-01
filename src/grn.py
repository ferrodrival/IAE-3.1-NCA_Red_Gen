"""NCA como red de regulación génica (Mjolsness et al., 1991) y el algoritmo genético que busca sus pesos."""
import numpy as np

# Parámetros que fija el notebook con configurar(...). Los que valen None empiezan así a propósito:
# si alguno falta, la función que lo usa falla en vez de correr con un valor inventado. Los que
# tienen valor aparecen en un valor por defecto de una función y llevan el del notebook.
ELITE = None
FORMADA = None
GENERACIONES = None
GENES = None
HASTA = None
LAMBDA = None
PESO_REPOSO = None
POBLACION = None
TAM = None
TAM_GENOMA = None
objetivo = None


def configurar(**parametros):
    """Fija los parámetros del módulo (los mismos nombres que en el notebook)."""
    for nombre, valor in parametros.items():
        if nombre not in ('ELITE', 'FORMADA', 'GENERACIONES', 'GENES', 'HASTA', 'LAMBDA', 'PESO_REPOSO', 'POBLACION', 'TAM', 'TAM_GENOMA', 'objetivo'):
            raise KeyError("parámetro desconocido: " + nombre)
        globals()[nombre] = valor


def mostrar(matriz):
    """Imprime una matriz como texto: '#' donde el valor pasa de 0.5."""
    for fila in matriz:
        print("".join("#" if v > 0.5 else "." for v in fila))


def crear_objetivo(nombre):
    """
    Devuelve una matriz TAM x TAM con 1 donde debe haber tejido encendido.

    OJO: todas las células usan la misma regla y la semilla está en el centro,
    así que solo pueden salir formas simétricas. Un kanji cualquiera no se puede.
    """
    y, x = np.mgrid[:TAM, :TAM]
    c = TAM // 2
    cuadrada = np.maximum(abs(y - c), abs(x - c))    # distancia "en cuadrado" al centro
    redonda = np.sqrt((y - c) ** 2 + (x - c) ** 2)   # distancia normal al centro

    formas = {
        "cuadrado": cuadrada <= TAM // 4,
        "disco":    redonda <= TAM * 0.28,
        "kuchi":    (cuadrada <= TAM // 3) & (cuadrada >= TAM // 5),        # 口, cuadrado hueco
        "anillo":   (redonda <= TAM * 0.33) & (redonda >= TAM * 0.18),
    }
    return formas[nombre].astype(float)


def sigmoide(x):
    """Respuesta suave entre 0 y 1."""
    return 1 / (1 + np.exp(-x))


def promedio_vecinas(estado):
    """Lo que le llega a cada célula: el promedio de sus 8 vecinas (fuera del tejido cuenta 0)."""
    p = np.pad(estado, ((1, 1), (1, 1), (0, 0)))
    filas = p[:-2] + p[1:-1] + p[2:]                        # suma de 3 hacia arriba y abajo
    caja = filas[:, :-2] + filas[:, 1:-1] + filas[:, 2:]    # y de 3 hacia los lados
    return (caja - estado) / 8                              # quitamos la propia célula


def leer_genoma(genoma):
    """Parte el genoma en las tres piezas de la red: W, U y b."""
    n = GENES * GENES
    W = genoma[:n].reshape(GENES, GENES)
    U = genoma[n:2 * n].reshape(GENES, GENES)
    b = genoma[2 * n:]
    return W, U, b


def paso(estado, W, U, b):
    """Un paso de desarrollo: todas las células aplican su red a la vez."""
    senal = estado @ W + promedio_vecinas(estado) @ U + b
    return (1 - LAMBDA) * estado + LAMBDA * sigmoide(senal)


def tejido_inicial():
    """Todo el tejido apagado salvo UNA célula organizadora en el centro."""
    estado = np.zeros((TAM, TAM, GENES))
    estado[TAM // 2, TAM // 2, :] = 1        # la organizadora: todos sus genes encendidos
    return estado


def desarrollar(genoma, pasos):
    """Deja que la red actúe desde el tejido inicial. Devuelve el gen visible (el 0) en cada paso."""
    W, U, b = leer_genoma(genoma)
    estado = tejido_inicial()

    historia = [estado[:, :, 0]]
    for _ in range(pasos):
        estado = paso(estado, W, U, b)
        historia.append(estado[:, :, 0])
    return historia


def acierto(expresion, objetivo):
    """Porcentaje de células que están encendidas o apagadas como deben."""
    return 100 * np.mean((expresion > 0.5) == (objetivo > 0.5))


def error(genoma):
    """
    Qué tan lejos está el organismo de lo que queremos. Menos es mejor.

    No basta con acertar en un momento: la evolución optimiza exactamente lo que se
    mide, y si solo se mira un instante encuentra formas que aparecen y luego se
    deshacen. Por eso se piden dos cosas:
      1. que la forma sea correcta en TODOS los pasos, de FORMADA a HASTA
      2. que al final el tejido esté en reposo: que ningún gen siga cambiando
    """
    W, U, b = leer_genoma(genoma)
    estado = tejido_inicial()
    errores_forma = []

    for t in range(1, HASTA + 1):
        anterior = estado
        estado = paso(estado, W, U, b)
        if t >= FORMADA:
            errores_forma.append(np.mean((estado[:, :, 0] - objetivo) ** 2))

    sigue_cambiando = np.mean(np.abs(estado - anterior))      # todos los genes, no solo el visible
    return np.mean(errores_forma) + PESO_REPOSO * sigue_cambiando


def torneo(errores, rng):
    """Elige 3 genomas al azar y se queda con el de menor error."""
    candidatos = rng.integers(0, len(errores), 3)
    return candidatos[np.argmin(errores[candidatos])]


def cruzar(madre, padre, rng):
    """Cada peso del hijo viene, a cara o cruz, de la madre o del padre."""
    return np.where(rng.random(len(madre)) < 0.5, madre, padre)


def fuerza_de_mutacion(modo, generacion, error_padres, mejor, peor):
    """Cuánto ruido se le suma al hijo. Aquí está la mutación condicionada."""
    if modo == "aleatoria":
        return 0.3                                              # *VAR* siempre igual
    if modo == "tiempo":
        return 0.5 * 0.1 ** (generacion / (GENERACIONES - 1))  # *VAR* de 0.5 baja a 0.05
    if modo == "estres":
        estres = (error_padres - mejor) / (peor - mejor + 1e-9) # 0 = padres buenos, 1 = malos
        return 0.3 * (0.3 + 1.7 * estres)                       # *VAR* de 0.09 a 0.6


def mutar(hijo, fuerza, rng):
    """Suma ruido a todos los pesos del hijo."""
    return hijo + fuerza * rng.normal(0, 1, len(hijo))


def evolucionar(modo, semilla, avisar=True):
    """Devuelve el mejor genoma encontrado y el error del mejor en cada generación."""
    rng = np.random.default_rng(semilla)
    poblacion = rng.normal(0, 1, (POBLACION, TAM_GENOMA))    # genomas iniciales al azar
    curva = []

    if avisar:
        print(" gen    mejor error   error medio   acierto del mejor")

    for gen in range(GENERACIONES):
        # 1. evaluar y ordenar de mejor a peor
        errores = np.array([error(g) for g in poblacion])
        orden = np.argsort(errores)
        poblacion, errores = poblacion[orden], errores[orden]
        curva.append(errores[0])

        if avisar and (gen % 10 == 0 or gen == GENERACIONES - 1):
            forma = desarrollar(poblacion[0], HASTA)[-1]
            print("{:4d}     {:.4f}        {:.4f}         {:5.1f}%".format(
                gen, errores[0], errores.mean(), acierto(forma, objetivo)))

        # 2. la élite pasa intacta
        nueva = list(poblacion[:ELITE])

        # 3. el resto son hijos: torneo, cruce y mutación
        while len(nueva) < POBLACION:
            m, p = torneo(errores, rng), torneo(errores, rng)
            hijo = cruzar(poblacion[m], poblacion[p], rng)
            fuerza = fuerza_de_mutacion(modo, gen, (errores[m] + errores[p]) / 2, errores[0], errores[-1])
            nueva.append(mutar(hijo, fuerza, rng))

        poblacion = np.array(nueva)

    return poblacion[0], curva      # el primero de la élite es el mejor


def efecto(peso):
    """Traduce un peso a palabras."""
    if abs(peso) < 0.5:
        return "casi nada"
    return "activa" if peso > 0 else "reprime"
