#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Pruebas unitarias para el sistema de criptoanálisis
Autor: Diego Hector Maraboli
Copyright (c) 2026 Diego Hector Maraboli. Todos los derechos reservados.
Licencia: Uso académico y de investigación. Prohibida la comercialización sin autorización.
Versión: 6.0
Fecha: Abril 2026
"""

import numpy as np
from ciphers import Ciphers
from protocol_analyzer import ProtocolAnalyzer
from constants import CIFRADO_COMPLETO

def test_beaufort():
    plain = 'HELLO'
    key = 'KEY'
    cipher_int = Ciphers.text_to_int(plain)
    key_int = Ciphers.text_to_int(key)
    key_extended = np.tile(key_int, int(np.ceil(len(cipher_int) / len(key_int))))[:len(cipher_int)]
    cipher_int = (key_extended - cipher_int) % 26
    cipher = Ciphers.int_to_text(cipher_int)
    decrypted = Ciphers.beaufort_decrypt_single(cipher, key)
    assert decrypted == plain
    print('✓ Beaufort involutivo funciona')

def test_etpmliab():
    decrypted = Ciphers.beaufort_decrypt_single(CIFRADO_COMPLETO, 'ETPMLIAB')
    L3_dec = decrypted[9:19]
    assert ProtocolAnalyzer.detect_aaa(L3_dec)
    print('✓ ETPMLIAB produce AAA')

if __name__ == '__main__':
    test_beaufort()
    test_etpmliab()
    print('Todas las pruebas pasaron')
