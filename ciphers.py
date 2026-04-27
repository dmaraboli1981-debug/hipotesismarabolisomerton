#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Módulo de algoritmos de cifrado/descifrado (Beaufort, Vigenère)
Autor: Diego Hector Maraboli
Copyright (c) 2026 Diego Hector Maraboli. Todos los derechos reservados.
Licencia: Uso académico y de investigación. Prohibida la comercialización sin autorización.
Versión: 6.0
Fecha: Abril 2026
"""

import numpy as np
from constants import CIFRADO_COMPLETO

class Ciphers:
    @staticmethod
    def text_to_int(text):
        return np.array([ord(c) - ord('A') for c in text.upper() if c.isalpha()])
    
    @staticmethod
    def int_to_text(int_array):
        return ''.join([chr(i + ord('A')) for i in int_array])
    
    @staticmethod
    def beaufort_decrypt_vectorized(cipher_int, keys_int):
        n_keys = len(keys_int)
        cipher_repeated = np.tile(cipher_int, (n_keys, 1))
        max_len = len(cipher_int)
        keys_extended = np.zeros((n_keys, max_len), dtype=int)
        for i, key in enumerate(keys_int):
            repeats = int(np.ceil(max_len / len(key)))
            extended = np.tile(key, repeats)[:max_len]
            keys_extended[i] = extended
        plain_int = (keys_extended - cipher_repeated) % 26
        return plain_int
    
    @staticmethod
    def beaufort_decrypt_single(ciphertext, key):
        cipher_int = Ciphers.text_to_int(ciphertext)
        key_int = Ciphers.text_to_int(key)
        key_extended = np.tile(key_int, int(np.ceil(len(cipher_int) / len(key_int))))[:len(cipher_int)]
        plain_int = (key_extended - cipher_int) % 26
        return Ciphers.int_to_text(plain_int)
    
    @staticmethod
    def vigenere_decrypt_single(ciphertext, key):
        cipher_int = Ciphers.text_to_int(ciphertext)
        key_int = Ciphers.text_to_int(key)
        key_extended = np.tile(key_int, int(np.ceil(len(cipher_int) / len(key_int))))[:len(cipher_int)]
        plain_int = (cipher_int - key_extended) % 26
        return Ciphers.int_to_text(plain_int)
