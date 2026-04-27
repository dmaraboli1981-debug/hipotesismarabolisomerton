#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Módulo de métricas estadísticas clásicas
Autor: Diego Hector Maraboli
Copyright (c) 2026 Diego Hector Maraboli. Todos los derechos reservados.
Licencia: Uso académico y de investigación. Prohibida la comercialización sin autorización.
Versión: 6.0
Fecha: Abril 2026
"""

import numpy as np
from collections import Counter
from constants import FREQ_ENGLISH

class Metrics:
    @staticmethod
    def chi_squared(text):
        text = text.upper()
        n = len(text)
        if n == 0: return 0.0
        observed = Counter(text)
        chi2 = 0.0
        for letter, expected_freq in FREQ_ENGLISH.items():
            expected = expected_freq * n
            observed_count = observed.get(letter, 0)
            if expected > 0:
                chi2 += ((observed_count - expected) ** 2) / expected
        return chi2
    
    @staticmethod
    def shannon_entropy(text):
        text = text.upper()
        n = len(text)
        if n == 0: return 0.0
        freq = Counter(text)
        entropy = 0.0
        for count in freq.values():
            p = count / n
            if p > 0:
                entropy -= p * np.log2(p)
        return entropy
    
    @staticmethod
    def coincidence_index(text):
        text = text.upper()
        n = len(text)
        if n <= 1: return 0.0
        freq = Counter(text)
        ic = sum(count * (count - 1) for count in freq.values()) / (n * (n - 1))
        return ic
    
    @staticmethod
    def vowel_ratio(text):
        text = text.upper()
        if len(text) == 0: return 0.0
        vowels = set('AEIOU')
        n_vowels = sum(1 for c in text if c in vowels)
        return n_vowels / len(text)
