#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Módulo de generación de claves candidatas (sistemáticas y aleatorias)
Autor: Diego Hector Maraboli
Versión: 6.0
"""

import numpy as np
import random
from constants import (
    CIFRADO_COMPLETO, LINEAS, MIN_KEY_LENGTH, MAX_KEY_LENGTH, 
    LITERATURE_KEYS, RANDOM_SEED
)

class KeyGenerator:
    def __init__(self, cipher_text=CIFRADO_COMPLETO):
        self.cipher_text = cipher_text
        self.lines = dict(LINEAS)  # LINEAS es dict de strings

    def generate_systematic_keys(self) -> list:
        """Genera claves sistemáticas basadas en subcadenas del texto."""
        keys = set()

        # Subcadenas de líneas individuales
        for line_name, line_text in self.lines.items():
            max_len = len(line_text)
            for length in range(MIN_KEY_LENGTH, min(MAX_KEY_LENGTH, max_len) + 1):
                for i in range(0, max_len - length + 1):
                    keys.add(line_text[i:i+length])

        # Combinaciones cruzadas (últimos n de una línea + primeros m de la siguiente)
        line_names = list(self.lines.keys())
        for i in range(len(line_names) - 1):
            curr = line_names[i]
            nxt = line_names[i+1]
            txt_curr = self.lines[curr]
            txt_nxt = self.lines[nxt]
            for n in range(1, 5):
                for m in range(1, 6):
                    if n <= len(txt_curr) and m <= len(txt_nxt):
                        key = txt_curr[-n:] + txt_nxt[:m]
                        if MIN_KEY_LENGTH <= len(key) <= MAX_KEY_LENGTH:
                            keys.add(key)

        # Claves de literatura previa
        for key in LITERATURE_KEYS:
            if MIN_KEY_LENGTH <= len(key) <= MAX_KEY_LENGTH:
                keys.add(key)

        return sorted(keys, key=lambda x: (len(x), x))

    @staticmethod
    def generate_random_keys(n: int, min_len: int = MIN_KEY_LENGTH,
                            max_len: int = MAX_KEY_LENGTH,
                            seed: int = RANDOM_SEED) -> list:
        """Genera claves aleatorias para baseline."""
        random.seed(seed)
        np.random.seed(seed)
        alphabet = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        keys = []
        for _ in range(n):
            key_len = random.randint(min_len, max_len)
            keys.append(''.join(random.choices(alphabet, k=key_len)))
        return keys
