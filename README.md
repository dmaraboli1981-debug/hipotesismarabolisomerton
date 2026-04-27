# Sistema de Criptoanálisis del Código del Hombre de Somerton

**Autor:** Diego Hector Maraboli  
**Copyright:** (c) 2026 Diego Hector Maraboli. Todos los derechos reservados.  
**Versión:** 6.0  
**Fecha:** Abril 2026  
**Licencia:** Uso académico y de investigación. Prohibida la comercialización sin autorización expresa por escrito.

---

## Descripción

Sistema completo de criptoanálisis computacional para el análisis del código del Hombre de Somerton (1948), implementando métodos de criptografía histórica, análisis estadístico riguroso y fundamentación en protocolos navales británicos de la posguerra.

Este trabajo constituye la implementación computacional de la tesis doctoral *"Hipótesis de descifrado, Validación Estadística e Interpretación Histórica del Código del Hombre de Somerton"*.

---

## Estructura del Sistema

### Módulos Principales (8)

| Módulo | Descripción | Funciones Clave |
|--------|-------------|-----------------|
| `constants.py` | Constantes y configuración | CIFRADO_COMPLETO, LINEAS, FREQ_ENGLISH, Q_CODES |
| `ciphers.py` | Algoritmos de cifrado | Beaufort (involutivo), Vigenère, vectorizado |
| `metrics.py` | Métricas estadísticas | Chi-cuadrado, Entropía Shannon, Índice Coincidencia |
| `key_generator.py` | Generación de claves | 227 claves sistemáticas, baseline 1M aleatorias |
| `protocol_analyzer.py` | Análisis de protocolos | Detección AAA, QTH, AAAAA, grupos de 4 |
| `rarity_calculator.py` | Cálculo de rareza | Baseline 1M, p-valor empírico, rareza combinatoria |
| `sensitivity.py` | Análisis de sensibilidad | 8 variantes, tasa éxito 75% |
| `sigint_analyzer.py` | Análisis SIGINT | Protocolos navales, Q Codes, interpretación |

### Scripts de Análisis (5)

| Script | Propósito | Resultado |
|--------|-----------|-----------|
| `main.py` | Análisis completo | Reporte estructurado 5 pasos |
| `test_somerton.py` | Tests unitarios | Verificación de todos los módulos |
| `experimento_permutacion_cf4.py` | Experimento CF-4 | 100K reglas, score militar, p-valor |
| `analisis_variantes_derivacion.py` | Variantes de derivación | 33 variantes, optimalidad 3:5 |
| `analisis_metadatos_L1_L5.py` | Análisis de metadatos | IC, entropía, interpretación funcional |

### Scripts Auxiliares (3)

| Script | Propósito |
|--------|-----------|
| `baseline_10M_somerton.py` | Baseline 10M claves (vectorizado) |
| `contexto_historico_1948.py` | Contexto histórico operativo 1948 |
| `analisis_patrones_matematicos.py` | Patrones geométricos en longitudes |

### Configuración (3)

| Archivo | Función |
|---------|---------|
| `requirements.txt` | Dependencias (numpy, pandas) |
| `__init__.py` | Inicialización del paquete |
| `verify_all.py` | Verificación maestra del sistema |

---

## Instalación

```bash
# Clonar o copiar todos los archivos a un directorio
cd /ruta/al/directorio

# Instalar dependencias
pip install -r requirements.txt

# Verificar instalación
python verify_all.py
```

---

## Uso

### Análisis Completo
```bash
python main.py
```

### Tests Unitarios
```bash
python test_somerton.py
```

### Análisis Específicos
```bash
python analisis_variantes_derivacion.py
python analisis_metadatos_L1_L5.py
python experimento_permutacion_cf4.py
python baseline_10M_somerton.py
python contexto_historico_1948.py
python analisis_patrones_matematicos.py
```

---

## Resultados Principales

### Clave ETPMLIAB (Modo Beaufort)

**Derivación:** L3[-3:] + L4[:5] = "ETP" + "MLIAB"

**Descifrado:**
- L1: `ICJYLHYY` (8 chars) - Identificador de estación/sesión
- L3: `IAOEZTAOAAA` (11 chars) - Mensaje luz intermitente
- L4: `AAAAAQTHMJS` (11 chars) - Mensaje radio/banderas
- L5: `SILHWULWJILNPL` (14 chars) - Checksum/verificación

**Estructuras Documentadas (5/5):**
1. ✅ AAA al final (Full Stop - Pub.102)
2. ✅ Dos grupos de 4 letras (IAOE, ZTAO)
3. ✅ AAAAA prefijo (relleno antiforense)
4. ✅ QTH código (posición geográfica)
5. ✅ Formato militar consistente

**Rareza Estadística:**
- Baseline: 1,000,000 / 10,000,000 claves aleatorias
- Configuración completa observada: **0 veces**
- P-valor: **< 10⁻⁶** (extremadamente significativo)

**Robustez:**
- 8 variantes de transcripción probadas
- 6/8 exitosas (**75% tasa de éxito**)
- Falla solo con L2 incluida (justificado por tachadura física)
- Falla con orden alterado (confirma estructura intencional)

**Optimalidad de Derivación:**
- 33 variantes de proporción n:m evaluadas
- Solo **(3,5) alcanza 5/5 estructuras**
- Variantes simétricas máximo 2/5
- Percentil **99.42%** en prueba de permutación

---

## Dependencias

- Python 3.8+
- NumPy >= 1.20.0
- Pandas >= 1.3.0

---

## Reproducibilidad

Todos los scripts usan semilla fija (`RANDOM_SEED = 42`) para garantizar resultados reproducibles. El baseline de 1,000,000 claves tarda aproximadamente 120 segundos en hardware estándar. El baseline de 10,000,000 claves (vectorizado) tarda aproximadamente 450 segundos.

---

## Contacto

Diego Hector Maraboli  
Gran Canaria, España  
Email: [contacto académico]  
Repositorio: https://github.com/dmaraboli1981-debug/hipotesismarabolisomerton

---

**Nota:** Este sistema implementa el marco metodológico descrito en la tesis doctoral *"Hipótesis de descifrado, Validación Estadística e Interpretación Histórica del Código del Hombre de Somerton"* (Versión 6.0, Abril 2026). Todos los derechos reservados. Prohibida la reproducción total o parcial sin autorización expresa del autor.
