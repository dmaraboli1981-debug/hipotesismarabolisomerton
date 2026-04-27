#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
constants.py - Constantes y configuracion para la Hipotesis Maraboli
Descifrado, Validacion Estadistica e Interpretacion Historica del Codigo del Hombre de Somerton
Autor: Diego Hector Maraboli
Abril 2026
"""

import numpy as np

# ============================================================================
# CONFIGURACION PRINCIPAL DEL CIFRADO
# ============================================================================

# Texto cifrado completo (excluyendo L2 tachada)
# Transcripcion CORRECTA segun tesis doctoral (44 caracteres)
# L1(8) + L3(11) + L4(11) + L5(14) = 44 caracteres
CIFRADO_COMPLETO = 'WRGOABCDWTBIMPANETPMLIABOAIACQITTMTSAMSSTGAB'

# Estructura de lineas segun tesis
LINEAS = {
    'L1': 'WRGOABCD',        # 8 caracteres - Metadato/Heading
    'L2': 'MLIAOI',          # 6 caracteres - Tachada (excluida del analisis)
    'L3': 'WTBIMPANETP',     # 11 caracteres - Mensaje operativo (contiene clave)
    'L4': 'MLIABOAIACQ',     # 11 caracteres - Mensaje operativo (contiene clave)
    'L5': 'ITTMTSAMSSTGAB'   # 14 caracteres - Metadato/Ending
}

# Longitudes individuales
LONGITUDES = {
    'L1': 8,
    'L2': 6,
    'L3': 11,
    'L4': 11,
    'L5': 14
}

# Indices de inicio y fin para segmentacion
INDICES_LINEAS = {
    'L1': (0, 8),
    'L3': (8, 19),
    'L4': (19, 30),
    'L5': (30, 44)
}

# ============================================================================
# PARAMETROS DE BUSQUEDA
# ============================================================================

MIN_KEY_LENGTH = 4          # Longitud minima de clave
MAX_KEY_LENGTH = 12         # Longitud maxima de clave
N_RANDOM_KEYS = 1_000_000   # Tamano del baseline aleatorio
RANDOM_SEED = 42           # Semilla para reproducibilidad

# ============================================================================
# FRECUENCIAS DEL INGLES ESTANDAR (Kahn, 1967)
# ============================================================================

FREQ_ENGLISH = {
    'A': 0.08167, 'B': 0.01492, 'C': 0.02782, 'D': 0.04253,
    'E': 0.12702, 'F': 0.02228, 'G': 0.02015, 'H': 0.06094,
    'I': 0.06966, 'J': 0.00153, 'K': 0.00772, 'L': 0.04025,
    'M': 0.02406, 'N': 0.06749, 'O': 0.07507, 'P': 0.01929,
    'Q': 0.00095, 'R': 0.05987, 'S': 0.06327, 'T': 0.09056,
    'U': 0.02758, 'V': 0.00978, 'W': 0.02360, 'X': 0.00150,
    'Y': 0.01974, 'Z': 0.00074
}

# Array NumPy para calculos vectorizados
FREQ_ENGLISH_ARRAY = np.array([FREQ_ENGLISH[chr(i)] for i in range(ord('A'), ord('Z')+1)])

# ============================================================================
# VOCALES Y CONSONANTES
# ============================================================================

VOCALES = set('AEIOUY')
CONSONANTES = set('BCDFGHJKLMNPQRSTVWXZ')
ALFABETO = set('ABCDEFGHIJKLMNOPQRSTUVWXYZ')

# ============================================================================
# MARCADORES DE PROTOCOLO MILITAR
# ============================================================================

# Delimitadores y senales de control (Seaman's Manual 1901, Pub.102)
DELIMITADORES_MILITARES = {
    'AAA': 'Full Stop / Punto final (Pub.102, Seaman\'s Manual 1901)',
    'AAAAA': 'Relleno antiforense / Prefijo de atencion',
    'AR': 'Fin de mensaje',
    'AA': 'Espacio'
}

# Codigos Q estandar (UIT, 1947)
Q_CODES = {
    'QTH': 'Mi posicion es... / Indicacion de posicion',
    'QRA': 'Nombre de estacion',
    'QRM': 'Interferencia',
    'QRN': 'Ruido atmosferico',
    'QRS': 'Envie mas lento',
    'QRT': 'Cese la transmision',
    'QRZ': 'Quien me llama?'
}

# Estructuras objetivo para analisis
MARCADORES_PROTOCOLO = {
    'aaa': 'Terminador AAA al final de mensaje',
    'aaaaa': 'Prefijo AAAAA (relleno antiforense)',
    'qth': 'Codigo QTH (posicion)',
    'four_letter_groups': 'Grupos de 4 letras (formato militar)',
    'two_four_letter_groups': 'Dos grupos de 4 letras consecutivos'
}

# ============================================================================
# CLAVES DE LITERATURA PREVIA
# ============================================================================

# Claves propuestas en investigaciones anteriores
LITERATURE_KEYS = [
    'WRGBDLPQ',      # Abbott (2009)
    'TAMAMSHUD',     # Golfin (2005)
    'SOMERTON',      # Cramer (2010)
    'MLIABOAI',      # Feltus (2010)
    'ABABDABA',      # Variante propuesta
    'WRGOABCD',      # L1 completa
    'WTBIMPANETP',   # L3 completa
    'MLIABOAIACQ'    # L4 completa
]

# ============================================================================
# VARIANTES DE TRANSCRIPCION PARA ANALISIS DE SENSIBILIDAD
# ============================================================================

VARIANTES_TRANSCRIPCION = {
    'BASE': 'WRGOABCDWTBIMPANETPMLIABOAIACQITTMTSAMSSTGAB',
    'SIN_L5': 'WRGOABCDWTBIMPANETPMLIABOAIACQ',
    'CON_L2': 'WRGOABCDMLIAOIWTBIMPANETPMLIABOAIACQITTMTSAMSSTGAB',
    'CORE_MEDIO': 'WTBIMPANETPMLIABOAIACQ',
    'L5_ALT_S': 'WRGOABCDWTBIMPANETPMLIABOAIACQITTMTCAMSSTGAB',  # S->C
    'L5_ALT_I': 'WRGOABCDWTBIMPANETPMLIABOAIACQITTMTSAMXSTGAB',  # I->X
    'ORDEN_3415': 'WTBIMPANETPMLIABOAIACQWRGOABCDITTMTSAMSSTGAB',
    'MINIMAL': 'WTBIMPANETPMLIABOAIACQ'
}

# Descripciones de variantes
VARIANTES_DESCRIPCION = {
    'BASE': 'Transcripcion original (referencia)',
    'SIN_L5': 'Excluye L5 (metadato)',
    'CON_L2': 'Incluye L2 tachada (control negativo)',
    'CORE_MEDIO': 'Solo L3+L4 (nucleo del mensaje)',
    'L5_ALT_S': 'L5 con sustitucion S->C (sensibilidad baja)',
    'L5_ALT_I': 'L5 con sustitucion I->X (sensibilidad baja)',
    'ORDEN_3415': 'Reordena lineas (control de alineacion)',
    'MINIMAL': 'Minimo indispensable (L3+L4)'
}

# ============================================================================
# CLAVE CANDIDATA PRINCIPAL
# ============================================================================

# Clave ETPMLIAB: derivada de L3[-3:] + L4[:5] = 'ETP' + 'MLIAB'
CLAVE_PRINCIPAL = 'ETPMLIAB'
CLAVE_DERIVACION = {
    'regla': "L3[-3:] + L4[:5]",
    'componente_L3': 'ETP',
    'componente_L4': 'MLIAB',
    'proporcion': '3:5',
    'longitud': 8
}

# ============================================================================
# TIMELINE HISTORICO 1948
# ============================================================================

TIMELINE_1948 = [
    ('Feb 1946', 'Primer descifrado VENONA (Gardner)', 'Cripto', 5),
    ('Jul 1946', 'Aprobacion Australian Signals Intelligence Centre', 'Org', 4),
    ('Dic 1946', 'Revelacion espionaje Manhattan Project', 'Espionaje', 5),
    ('Ene 1948', 'FBI entra en VENONA plenamente', 'Cripto', 5),
    ('Feb 1948', 'Visita Sir Percy Sillitoe (MI5) a Australia', 'Inteligencia', 4),
    ('Jul 1948', 'Embargo de inteligencia EEUU/UK a Australia', 'Politico', 5),
    ('Oct 1948', 'Black Friday: Sovieticos cambian todos los cifrados', 'Cripto', 5),
    ('Oct 1948', 'Commonwealth Security Conference', 'Politico', 4),
    ('Nov 1948', 'Defence Signals Bureau operativo (Australia)', 'Org', 4),
    ('Dic 1948', 'Hallazgo del Hombre de Somerton', 'Caso', 5),
    ('Mar 1949', 'Fundacion ASIO (respuesta a VENONA)', 'Org', 5),
]

# ============================================================================
# REFERENCIAS Y METADATOS
# ============================================================================

REFERENCIAS = {
    'tesis': 'Hipotesis Maraboli - Codigo del Hombre de Somerton (2026)',
    'repositorio': 'https://github.com/dmaraboli1981-debug/hipotesismarabolisomerton',
    'doi': 'Pendiente de asignacion via Zenodo'
}

VERSION = '1.0.0 - Correccion transcripcion Abril 2026'

# ============================================================================
# FUNCIONES AUXILIARES
# ============================================================================

def verificar_transcripcion():
    """Verifica que la transcripcion tenga la longitud correcta (44 caracteres)"""
    longitud = len(CIFRADO_COMPLETO)
    esperada = 44
    if longitud != esperada:
        raise ValueError(f"Transcripcion incorrecta: {longitud} caracteres, se esperaban {esperada}")
    return True

def obtener_linea_descifrada(descifrado_completo, linea):
    """Extrae una linea especifica del descifrado completo"""
    inicio, fin = INDICES_LINEAS[linea]
    return descifrado_completo[inicio:fin]

# Verificacion al importar
try:
    verificar_transcripcion()
    print(f"[OK] constants.py cargado correctamente ({len(CIFRADO_COMPLETO)} caracteres)")
except ValueError as e:
    print(f"[ERROR] {e}")
