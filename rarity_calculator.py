#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Módulo para calcular la rareza combinatoria de una configuración estructural
en un baseline de claves
Autor: Diego Hector Maraboli
Versión: 6.0
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np
from ciphers import Ciphers
from protocol_analyzer import ProtocolAnalyzer

class RarityCalculator:
    def __init__(self, cipher_text):
        self.cipher_text = cipher_text
        # Crear instancias internamente
        self.ciphers = Ciphers()
        self.analyzer = ProtocolAnalyzer()

    def count_configuration_in_baseline(self, baseline_keys, target_config):
        """
        Cuenta cuántas claves en baseline_keys producen una configuración estructural
        que coincide con target_config (diccionario).
        """
        count = 0
        for key in baseline_keys:
            plain = self.ciphers.beaufort_decrypt_single(self.cipher_text, key)
            l3 = plain[8:19]  # índices fijos
            l4 = plain[19:30]
            struct_l3 = self.analyzer.detect_structures(l3)
            struct_l4 = self.analyzer.detect_structures(l4)

            combined = {
                'aaa': struct_l3['aaa'],
                'qth': struct_l4['qth'],
                'padding': struct_l4['padding'],
                'two_four_letter_groups': struct_l3['two_four_letter_groups']
            }

            if combined == target_config:
                count += 1
        return count
