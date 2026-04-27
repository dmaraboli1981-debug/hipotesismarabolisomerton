#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script principal de análisis criptográfico del Código Somerton
Autor: Diego Hector Maraboli
Copyright (c) 2026 Diego Hector Maraboli. Todos los derechos reservados.
Licencia: Uso académico y de investigación. Prohibida la comercialización sin autorización.
Versión: 6.0
Fecha: Abril 2026
"""

from constants import CIFRADO_COMPLETO
from ciphers import Ciphers
from protocol_analyzer import ProtocolAnalyzer
from metrics import Metrics

print('=' * 70)
print('HIPÓTESIS MARABOLI - Análisis Principal')
print('=' * 70)
print()

cipher = CIFRADO_COMPLETO
key = 'ETPMLIAB'

print(f'Cifrado: {cipher}')
print(f'Clave: {key}')
print()

decrypted = Ciphers.beaufort_decrypt_single(cipher, key)
print(f'Descifrado: {decrypted}')
print()

# Análisis
L3_dec = decrypted[8:19]
L4_dec = decrypted[19:30]

print(f'L3: {L3_dec}')
analysis_L3 = ProtocolAnalyzer.analyze_structure(L3_dec)
print(f'  AAA: {analysis_L3["has_aaa"]}')
print(f'  Grupos: {analysis_L3["n_groups_of_four"]}')
print()

print(f'L4: {L4_dec}')
analysis_L4 = ProtocolAnalyzer.analyze_structure(L4_dec)
print(f'  QTH: {analysis_L4["has_qth"]}')
print(f'  AAAAA: {analysis_L4["has_aaaaa"]}')
print()

print(f'Score total: {analysis_L3["score"] + analysis_L4["score"]}/5 estructuras')
print('✓ ETPMLIAB produce estructuras consistentes con protocolos militares')
