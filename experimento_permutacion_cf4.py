#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Prueba de permutación para el criterio CF-4 (circularidad derivacional)
Genera 10^5 reglas aleatorias y compara con la regla real
Autor: Diego Hector Maraboli
Versión: 6.0
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np
import random
import time
from ciphers import Ciphers
from protocol_analyzer import ProtocolAnalyzer

CIFRADO = "WRGOABCDWTBIMPANETPMLIABOAIACQITTMTSAMSSTGAB"
LINEAS = {'L1': (0, 8), 'L3': (8, 19), 'L4': (19, 30), 'L5': (30, 44)}
MIN_KEY_LEN, MAX_KEY_LEN = 4, 12
VOCALES = set('AEIOUY')

def military_score(text, analyzer):
    """Calcula un score militar para el texto."""
    if not text:
        return 0

    score = 0
    struct = analyzer.detect_structures(text)

    if struct['aaa']:
        score += 3

    vr = sum(1 for c in text if c in VOCALES) / len(text)
    if 0.70 <= vr <= 0.90:
        score += 2
    elif 0.50 <= vr < 0.70:
        score += 1

    if 8 <= len(text) <= 12:
        score += 1

    text_check = text[:-3] if text.endswith('AAA') else text
    if not any(c * 3 in text_check for c in set(text_check)):
        score += 1

    sonoras = sum(1 for c in text if c in 'BDG')
    if sonoras / len(text) <= 0.20:
        score += 1

    return min(score, 8)

def random_rule():
    """Genera una regla aleatoria de extracción de subcadenas."""
    line_names = list(LINEAS.keys())
    A, B = random.sample(line_names, 2)

    tipo_A = random.choice(['ultimos', 'primeros'])
    n = random.randint(1, min(6, LINEAS[A][1] - LINEAS[A][0]))
    if tipo_A == 'ultimos':
        subA = CIFRADO[LINEAS[A][1] - n:LINEAS[A][1]]
    else:
        subA = CIFRADO[LINEAS[A][0]:LINEAS[A][0] + n]

    tipo_B = random.choice(['ultimos', 'primeros'])
    m = random.randint(1, min(6, LINEAS[B][1] - LINEAS[B][0]))
    if tipo_B == 'ultimos':
        subB = CIFRADO[LINEAS[B][1] - m:LINEAS[B][1]]
    else:
        subB = CIFRADO[LINEAS[B][0]:LINEAS[B][0] + m]

    key = subA + subB
    if not (MIN_KEY_LEN <= len(key) <= MAX_KEY_LEN):
        return random_rule()
    return key

def main():
    # Reducido a 100,000 para prueba rápida (la tesis usa 10,000,000)
    n = 100_000
    print(f"Prueba de permutación CF-4: generando {n:,} reglas aleatorias...")

    cipher = Ciphers()
    analyzer = ProtocolAnalyzer()

    scores = np.zeros(n, dtype=np.int8)
    start = time.time()

    for i in range(n):
        key = random_rule()
        plain = cipher.beaufort_decrypt_single(CIFRADO, key)
        l3 = plain[LINEAS['L3'][0]:LINEAS['L3'][1]]
        scores[i] = military_score(l3, analyzer)

        if (i + 1) % 10_000 == 0:
            elapsed = time.time() - start
            print(f"  {i+1:,} reglas en {elapsed:.1f}s, media={np.mean(scores[:i+1]):.3f}")

    real_key = "ETPMLIAB"
    real_plain = cipher.beaufort_decrypt_single(CIFRADO, real_key)
    real_l3 = real_plain[LINEAS['L3'][0]:LINEAS['L3'][1]]
    real_score = military_score(real_l3, analyzer)

    n_ge = np.sum(scores >= real_score)
    p_val = n_ge / n

    print(f"\nReglas con score ≥ {real_score}: {n_ge} ({100*p_val:.4f}%)")
    print(f"p-valor empírico: {p_val:.6f}")
    print(f"Percentil de la regla real: {100*(1-p_val):.2f}%")
    print(f"Media: {np.mean(scores):.3f}, std: {np.std(scores):.3f}")
    print(f"\nNota: Este es un demo con {n:,} iteraciones.")
    print(f"La tesis usa 10,000,000 iteraciones para mayor precisión.")

if __name__ == "__main__":
    main()
