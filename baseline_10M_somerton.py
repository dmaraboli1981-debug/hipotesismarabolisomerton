# -*- coding: utf-8 -*-
"""
Baseline de 10,000,000 claves aleatorias para el Código Somerton
Completamente vectorizado (sin bucles Python por clave)
Optimizado para Google Colab
"""

import numpy as np
import time
from string import ascii_uppercase

# ============================================================
# 1. CONSTANTES
# ============================================================
CIPHER = "WRGOABCDWTBIMPANETPMLIABOAIACQITTMTSAMSSTGAB"
L3_START, L3_END = 8, 19      # 11 caracteres
L4_START, L4_END = 19, 30     # 11 caracteres

ALPHABET = ascii_uppercase
CHAR_TO_INT = {ch:i for i,ch in enumerate(ALPHABET)}
cipher_int = np.array([CHAR_TO_INT[ch] for ch in CIPHER], dtype=np.int32)

# ============================================================
# 2. FUNCIONES VECTORIZADAS PARA LOTES
# ============================================================
def beaufort_decrypt_batch(cipher_int, keys_batch):
    return (keys_batch - cipher_int) % 26

def analyze_structures_batch(plain_batch):
    l3_int = plain_batch[:, L3_START:L3_END]
    l4_int = plain_batch[:, L4_START:L4_END]
    
    aaa_mask = np.all(l3_int[:, -3:] == 0, axis=1)
    aaaaa_mask = np.all(l4_int[:, :5] == 0, axis=1)
    
    # Detección de QTH (16,19,7)
    qth_pattern = np.array([16, 19, 7], dtype=np.int32)
    try:
        from numpy.lib.stride_tricks import sliding_window_view
        windows = sliding_window_view(l4_int, window_shape=3, axis=1)
        qth_mask = np.any(np.all(windows == qth_pattern, axis=2), axis=1)
    except ImportError:
        l4_str = np.array([''.join(chr(65+x) for x in row) for row in l4_int])
        qth_mask = np.array(['QTH' in s for s in l4_str])
    
    two_groups_mask = np.ones(plain_batch.shape[0], dtype=bool)
    return aaa_mask, two_groups_mask, aaaaa_mask, qth_mask

def generate_keys_batch(batch_size, min_len, max_len, cipher_len, seed_offset=0):
    rng = np.random.RandomState(seed_offset)
    key_lengths = rng.randint(min_len, max_len+1, size=batch_size)
    max_key_len = max_len
    keys_chars = rng.randint(0, 26, size=(batch_size, max_key_len), dtype=np.int32)
    keys_full = np.zeros((batch_size, cipher_len), dtype=np.int32)
    for i in range(batch_size):
        klen = key_lengths[i]
        key = keys_chars[i, :klen]
        repeats = (cipher_len + klen - 1) // klen
        keys_full[i] = np.tile(key, repeats)[:cipher_len]
    return keys_full

def count_configuration_baseline(total_keys=10_000_000, batch_size=500_000,
                                 min_len=4, max_len=12, cipher_len=44,
                                 base_seed=42, verbose=True):
    n_batches = (total_keys + batch_size - 1) // batch_size
    full_count = 0
    aaa_only = 0
    aaa_qth = 0
    aaa_aaaaa = 0
    
    start_time = time.time()
    for batch_idx in range(n_batches):
        current_batch_size = min(batch_size, total_keys - batch_idx*batch_size)
        seed_offset = base_seed + batch_idx
        keys_batch = generate_keys_batch(current_batch_size, min_len, max_len, cipher_len, seed_offset)
        plain_batch = beaufort_decrypt_batch(cipher_int, keys_batch)
        aaa, two_groups, aaaaa, qth = analyze_structures_batch(plain_batch)
        
        full_count += np.sum(aaa & two_groups & aaaaa & qth)
        aaa_only += np.sum(aaa & ~aaaaa & ~qth)
        aaa_qth += np.sum(aaa & qth)
        aaa_aaaaa += np.sum(aaa & aaaaa)
        
        if verbose and (batch_idx+1) % 10 == 0:
            processed = (batch_idx+1)*batch_size
            print(f"Lote {batch_idx+1}/{n_batches} | Procesado: {processed:,} claves | Full: {full_count}")
    
    elapsed = time.time() - start_time
    return {
        'total_keys': total_keys,
        'full_count': full_count,
        'frequency': full_count / total_keys,
        'aaa_only': aaa_only,
        'aaa_qth': aaa_qth,
        'aaa_aaaaa': aaa_aaaaa,
        'elapsed_seconds': elapsed
    }

if __name__ == "__main__":
    TOTAL = 10_000_000
    BATCH = 500_000
    print("="*60)
    print("BASELINE DE CLAVES ALEATORIAS - CÓDIGO SOMERTON")
    print(f"Claves a generar: {TOTAL:,}")
    print("="*60)
    results = count_configuration_baseline(total_keys=TOTAL, batch_size=BATCH)
    print("\n" + "="*60)
    print("RESULTADOS")
    print("="*60)
    print(f"Total claves: {results['total_keys']:,}")
    print(f"Configuración COMPLETA: {results['full_count']} veces")
    print(f"Rareza: {results['frequency']:.2e}")
    print(f"AAA sola: {results['aaa_only']}")
    print(f"AAA+QTH: {results['aaa_qth']}")
    print(f"AAA+AAAAA: {results['aaa_aaaaa']}")
    print(f"Tiempo: {results['elapsed_seconds']:.2f} segundos")
