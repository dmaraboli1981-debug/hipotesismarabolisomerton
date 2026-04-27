#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

"""
Módulo de análisis de sensibilidad
Autor: Diego Hector Maraboli
Versión: 6.0 (solo verifica AAA al final)
"""

from ciphers import Ciphers
from constants import CIFRADO_COMPLETO

class SensitivityAnalyzer:
    def __init__(self):
        self.ciphers = Ciphers()

    def define_variants(self):
        L1 = CIFRADO_COMPLETO[:8]
        L3 = CIFRADO_COMPLETO[8:19]
        L4 = CIFRADO_COMPLETO[19:30]
        L5 = CIFRADO_COMPLETO[30:44]

        variants = {
            "BASE": CIFRADO_COMPLETO,
            "SIN_L5": L1 + L3 + L4,
            "CON_L2": "WRGOABCD" + "MLIAOI" + L3 + L4 + L5,
            "CORE_MEDIO": L3 + L4,
            "L5_ALT_S": L1 + L3 + L4 + L5.replace('S', 'C', 1),
            "L5_ALT_I": L1 + L3 + L4 + L5.replace('I', 'X', 1),
            "ORDEN_3415": L3 + L4 + L1 + L5,
            "MINIMAL": L3 + L4
        }
        return variants

    def test_key_on_variant(self, key, variant_text):
        plain = self.ciphers.beaufort_decrypt_single(variant_text, key)

        if len(variant_text) == 44:
            l3 = plain[8:19]
        elif len(variant_text) == 30:
            l3 = plain[8:19]
        elif len(variant_text) == 11:
            l3 = plain
        elif len(variant_text) == 50:
            l3 = plain[14:25]
        elif len(variant_text) == 44 and variant_text.startswith("WTBIMPANETP"):
            l3 = plain[11:22]
        else:
            l3 = plain[:11] if len(plain) >= 11 else plain

        return l3.endswith('AAA')

    def run_sensitivity_analysis(self, key):
        variants = self.define_variants()
        results = {}
        for name, variant_text in variants.items():
            success = self.test_key_on_variant(key, variant_text)
            results[name] = success

        success_rate = sum(results.values()) / len(results) * 100
        return {
            'results': results,
            'success_rate': success_rate,
            'n_variants': len(results),
            'n_success': sum(results.values())
        }
