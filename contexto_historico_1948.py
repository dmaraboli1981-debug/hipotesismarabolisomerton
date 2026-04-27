#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Contexto histórico de operaciones de inteligencia 1948
Autor: Diego Hector Maraboli
Copyright (c) 2026 Diego Hector Maraboli. Todos los derechos reservados.
Licencia: Uso académico y de investigación. Prohibida la comercialización sin autorización.
Versión: 6.0
Fecha: Abril 2026
"""

from constants import TIMELINE_1948

print('=' * 70)
print('CONTEXTO HISTÓRICO 1948 (Punto 7)')
print('=' * 70)
print()

print('Timeline de eventos críticos:')
print('-' * 70)
for fecha, evento, tipo, impacto in TIMELINE_1948:
    print(f'{fecha:<12} {evento:<45} {"★" * impacto}')
print()

print('BLACK FRIDAY (Oct 1948):')
print('  Soviéticos cambiaron todos los cifrados.')
print('  → Crisis de inteligencia en Commonwealth.')
print('  → Necesidad de métodos ultra-seguros.')
print()

print('VINCULACIÓN: El método de eliminación responde a esta crisis.')
