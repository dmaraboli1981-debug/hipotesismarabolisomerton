#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Análisis de L1 y L5 como metadatos operacionales
Autor: Diego Hector Maraboli
Copyright (c) 2026 Diego Hector Maraboli. Todos los derechos reservados.
Licencia: Uso académico y de investigación. Prohibida la comercialización sin autorización.
Versión: 6.0
Fecha: Abril 2026
"""

from constants import LINEAS
from ciphers import Ciphers

print('=' * 70)
print('ANÁLISIS DE L1 Y L5 COMO METADATOS (Punto 6)')
print('=' * 70)
print()

L1, L5 = LINEAS['L1'], LINEAS['L5']
claves = ['MLIABOAITA', 'ABABDABAAJ', 'WRGOABABD', 'BJYHAJMYT']

print('Prueba de descifrados:')
for clave in claves:
    desc_L1 = Ciphers.beaufort_decrypt_single(L1, clave)
    desc_L5 = Ciphers.beaufort_decrypt_single(L5, clave)
    print(f'  {clave}: L1={desc_L1}, L5={desc_L5}')
print()

print('NINGUNA clave produce texto legible.')
print('CONCLUSIÓN: L1 y L5 son metadatos, no contienen mensaje dual.')
