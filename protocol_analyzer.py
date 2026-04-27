#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Módulo de análisis de estructuras documentadas (protocolos navales)
Autor: Diego Hector Maraboli
Copyright (c) 2026 Diego Hector Maraboli. Todos los derechos reservados.
Licencia: Uso académico y de investigación. Prohibida la comercialización sin autorización.
Versión: 6.0
Fecha: Abril 2026
"""

import re
from constants import MARCADORES_PROTOCOLO, Q_CODES

class ProtocolAnalyzer:
    @staticmethod
    def detect_aaa(text):
        return 'AAA' in text
    
    @staticmethod
    def detect_qth(text):
        return 'QTH' in text
    
    @staticmethod
    def detect_aaaaa(text):
        return text.startswith('AAAAA')
    
    @staticmethod
    def analyze_structure(text):
        groups = re.findall(r'[A-Z]{4}', text)
        has_dual = len(re.findall(r'([A-Z]{4})\s*([A-Z]{4})', text)) > 0
        return {
            'has_aaa': ProtocolAnalyzer.detect_aaa(text),
            'has_qth': ProtocolAnalyzer.detect_qth(text),
            'has_aaaaa': ProtocolAnalyzer.detect_aaaaa(text),
            'n_groups_of_four': len(groups),
            'has_dual_groups': has_dual,
            'score': sum([ProtocolAnalyzer.detect_aaa(text), ProtocolAnalyzer.detect_qth(text), ProtocolAnalyzer.detect_aaaaa(text), has_dual, len(groups) >= 2])
        }

    @staticmethod
    def detect_structures(text):
        """Analiza un texto (L3 o L4) y retorna la presencia/ausencia de estructuras documentadas."""
        result = {
            'aaa': text.endswith('AAA'),
            'qth': 'QTH' in text,
            'padding': text.startswith('AAAAA'),
            'four_letter_groups': False,
            'two_four_letter_groups': False,
            'raw_text': text
        }

        # Detectar grupos de 4 letras consecutivas en la parte sustantiva
        text_check = text[:-3] if text.endswith('AAA') else text
        if len(text_check) >= 4:
            groups = []
            for i in range(0, len(text_check) - 3, 4):
                groups.append(text_check[i:i+4])
            if len(groups) >= 2:
                result['two_four_letter_groups'] = True
                result['four_letter_groups'] = True
            elif len(groups) == 1:
                result['four_letter_groups'] = True

        return result

    @staticmethod
    def count_structures(structures):
        """Cuenta cuántas estructuras están presentes."""
        count = 0
        if structures.get('aaa', False):
            count += 1
        if structures.get('qth', False):
            count += 1
        if structures.get('padding', False):
            count += 1
        if structures.get('two_four_letter_groups', False):
            count += 2
        elif structures.get('four_letter_groups', False):
            count += 1
        return count
