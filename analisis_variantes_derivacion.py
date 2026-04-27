#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

"""
Análisis exhaustivo de variantes de derivación de clave para el código Somerton
Evalúa todas las combinaciones n:m para la regla L3[-n:] + L4[:m]
Autor: Diego Hector Maraboli
Versión: 6.0
"""

import numpy as np
import pandas as pd
from ciphers import Ciphers
from protocol_analyzer import ProtocolAnalyzer

# Texto cifrado y líneas
CIFRADO = "WRGOABCDWTBIMPANETPMLIABOAIACQITTMTSAMSSTGAB"
L3 = CIFRADO[8:19]  # "WTBIMPANETP"
L4 = CIFRADO[19:30]  # "MLIABOAIACQ"

def beaufort_decrypt(ciphertext, key):
    """Descifrado Beaufort."""
    cipher = Ciphers()
    return cipher.beaufort_decrypt_single(ciphertext, key)

def evaluate_structures(plaintext_l3, plaintext_l4, analyzer):
    """Evalúa las 5 estructuras documentadas en L3 y L4."""
    struct_l3 = analyzer.detect_structures(plaintext_l3)
    struct_l4 = analyzer.detect_structures(plaintext_l4)

    structures = {
        'aaa_l3': struct_l3['aaa'],
        'qth_l4': struct_l4['qth'],
        'aaaaa_l4': struct_l4['padding'],
        'two_groups_l3': struct_l3['two_four_letter_groups'],
        'one_group_l3': struct_l3['four_letter_groups'] and not struct_l3['two_four_letter_groups']
    }

    total = sum([
        structures['aaa_l3'],
        structures['qth_l4'],
        structures['aaaaa_l4'],
        2 if structures['two_groups_l3'] else (1 if structures['one_group_l3'] else 0)
    ])
    return structures, total

# --- Análisis de variantes sistemáticas ---
results = []
analyzer = ProtocolAnalyzer()

for n in range(1, 7):
    for m in range(1, 7):
        if 4 <= n + m <= 12:
            key = L3[-n:] + L4[:m]
            plain = beaufort_decrypt(CIFRADO, key)
            l3_p = plain[8:19]
            l4_p = plain[19:30]
            struct, score = evaluate_structures(l3_p, l4_p, analyzer)
            results.append({
                'n': n, 'm': m, 'key': key, 'length': len(key),
                'proportion': f"{n}:{m}", 'score': score,
                'aaa': struct['aaa_l3'], 'qth': struct['qth_l4'],
                'aaaaa': struct['aaaaa_l4'], 'two_groups': struct['two_groups_l3']
            })

df_results = pd.DataFrame(results)

print("=== ANÁLISIS DE VARIANTES DE DERIVACIÓN ===")
print(f"Total variantes evaluadas: {len(df_results)}")
print(f"\nDistribución de puntuaciones:")
print(df_results['score'].value_counts().sort_index(ascending=False))

print("\n=== TOP 10 VARIANTES ===")
print(df_results.nlargest(10, 'score')[['proportion', 'key', 'length', 'score', 'aaa', 'qth', 'aaaaa', 'two_groups']].to_string(index=False))

print(f"\n=== VARIANTE ÓPTIMA (3:5) ===")
optima = df_results[(df_results['n'] == 3) & (df_results['m'] == 5)]
print(optima[['key', 'score', 'aaa', 'qth', 'aaaaa', 'two_groups']].to_string(index=False))

# Guardar resultados completos
df_results.to_csv('resultados_variantes_derivacion.csv', index=False)
print("\nResultados completos guardados en 'resultados_variantes_derivacion.csv'")
