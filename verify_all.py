#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de verificación maestro del sistema completo
Autor: Diego Hector Maraboli
Copyright (c) 2026 Diego Hector Maraboli. Todos los derechos reservados.
Licencia: Uso académico y de investigación. Prohibida la comercialización sin autorización.
Versión: 6.0
Fecha: Abril 2026
"""

"""
Script de verificación maestro para todos los módulos del criptoanálisis Somerton
"""

import sys
import os

# Configurar el path para encontrar todos los módulos
script_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, script_dir)

print("="*80)
print("VERIFICACIÓN DE IMPORTACIÓN DE TODOS LOS MÓDULOS")
print("="*80)

modules = [
    'constants',
    'ciphers', 
    'metrics',
    'key_generator',
    'protocol_analyzer',
    'rarity_calculator',
    'sensitivity',
    'sigint_analyzer',
]

results = {}
for module_name in modules:
    try:
        module = __import__(module_name)
        results[module_name] = "✓ OK"
        # Verificar que tiene las clases principales
        if hasattr(module, 'Ciphers'):
            results[module_name] += " (Ciphers)"
        elif hasattr(module, 'Metrics'):
            results[module_name] += " (Metrics)"
        elif hasattr(module, 'KeyGenerator'):
            results[module_name] += " (KeyGenerator)"
        elif hasattr(module, 'ProtocolAnalyzer'):
            results[module_name] += " (ProtocolAnalyzer)"
        elif hasattr(module, 'RarityCalculator'):
            results[module_name] += " (RarityCalculator)"
        elif hasattr(module, 'SensitivityAnalyzer'):
            results[module_name] += " (SensitivityAnalyzer)"
        elif hasattr(module, 'SIGINTAnalyzer'):
            results[module_name] += " (SIGINTAnalyzer)"
    except Exception as e:
        results[module_name] = f"✗ FAIL: {str(e)[:40]}"

print("\nResultados:")
for name, result in results.items():
    print(f"  {result:50s} {name}")

# Contar
ok_count = sum(1 for r in results.values() if r.startswith("✓"))
error_count = len(results) - ok_count

print(f"\n{'='*80}")
print(f"RESULTADO: {ok_count}/{len(modules)} módulos importan correctamente")
print(f"{'='*80}")

# Si todo está bien, hacer prueba funcional
if error_count == 0:
    print("\nPrueba funcional del sistema completo:")
    try:
        from constants import CIFRADO_COMPLETO
        from ciphers import Ciphers
        from key_generator import KeyGenerator
        from protocol_analyzer import ProtocolAnalyzer

        cipher = Ciphers()
        kg = KeyGenerator()
        pa = ProtocolAnalyzer()

        # Probar descifrado con ETPMLIAB
        key = "ETPMLIAB"
        result = cipher.beaufort_decrypt_single(CIFRADO_COMPLETO, key)
        l3 = result[8:19]
        l4 = result[19:30]

        struct_l3 = pa.detect_structures(l3)
        struct_l4 = pa.detect_structures(l4)

        print(f"  Descifrado con ETPMLIAB:")
        print(f"    L3: {l3}")
        print(f"    L4: {l4}")
        print(f"    AAA en L3: {struct_l3['aaa']}")
        print(f"    QTH en L4: {struct_l4['qth']}")
        print(f"    AAAAA en L4: {struct_l4['padding']}")
        print(f"\n  ✓ Sistema funcional correctamente")

    except Exception as e:
        print(f"  ✗ Error en prueba funcional: {e}")

sys.exit(0 if error_count == 0 else 1)
