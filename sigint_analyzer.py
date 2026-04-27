#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Módulo de análisis de inteligencia de señales (SIGINT)
Autor: Diego Hector Maraboli
Versión: 6.0
"""

from constants import Q_CODES

class SIGINTAnalyzer:
    def __init__(self):
        self.q_codes = Q_CODES

    def segment_text(self, text: str) -> dict:
        result = {
            'original': text,
            'segments': [],
            'has_aaa': text.endswith('AAA'),
            'has_padding': text.startswith('AAAAA'),
            'q_codes': []
        }

        for qcode in self.q_codes.keys():
            if qcode in text:
                result['q_codes'].append({'code': qcode, 'meaning': self.q_codes[qcode]})

        if result['has_aaa']:
            core = text[:-3]
            result['segments'].append({'type': 'aaa_terminated', 'core': core, 'terminator': 'AAA'})

        if result['has_padding']:
            core_start = 0
            for i, c in enumerate(text):
                if c != 'A':
                    core_start = i
                    break
            padding = text[:core_start]
            core = text[core_start:]
            result['segments'].append({'type': 'padding', 'padding': padding, 'core': core})

        return result

    def interpret_operational_message(self, text: str) -> dict:
        segments = self.segment_text(text)
        interpretation = {
            'text': text,
            'segments': segments,
            'likely_medium': None,
            'interpretation': []
        }

        if segments['has_aaa']:
            interpretation['likely_medium'] = 'flashing_light'
            interpretation['interpretation'].append("Transmisión por luz intermitente (Flashing Light) según Pub.102")
        elif segments['has_padding'] or segments['q_codes']:
            interpretation['likely_medium'] = 'radio_or_flags'
            interpretation['interpretation'].append("Transmisión por radiotelegrafía o banderas (Q Codes, relleno antiforense)")

        for q in segments['q_codes']:
            interpretation['interpretation'].append(f"Código {q['code']}: {q['meaning']}")

        if segments['has_aaa']:
            core_seg = next((s for s in segments['segments'] if s['type'] == 'aaa_terminated'), None)
            if core_seg:
                interpretation['interpretation'].append(f"Contenido sustantivo: {core_seg['core']} (antes del terminador AAA)")

        pad_seg = next((s for s in segments['segments'] if s['type'] == 'padding'), None)
        if pad_seg:
            interpretation['interpretation'].append(f"Prefijo de relleno antiforense: {pad_seg['padding']}")
            interpretation['interpretation'].append(f"Contenido después del relleno: {pad_seg['core']}")

        return interpretation
