# Direction–Breadth Factor (DBF)

**Direction–Breadth Factor** es un descriptor experimental e invariante al
orden de la dirección firmada y el breadth efectivo de las magnitudes de una
serie periódica de PnLs. Está acotado en `[-1, 1]`, no tiene hiperparámetros y
debe leerse junto con CAGR y métricas de riesgo sensibles al recorrido, no como
un ranking universal.

[Leer en QINVIA](https://qinvia.com/es/research/direction-breadth-factor) ·
[Read on QINVIA](https://qinvia.com/research/direction-breadth-factor) ·
[English version](README.md) ·
[Notebook en español](notebooks/dbf_direction_breadth_factor_es.ipynb) ·
[Notebook en inglés](notebooks/dbf_direction_breadth_factor_en.ipynb)

> Technical/Discovery Note 0.1 · Documento no revisado por pares.

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.22179928.svg)](https://doi.org/10.5281/zenodo.22179928)

## Definición

Para log-retornos periódicos `r_t` y `N` observaciones:

```text
D±    = Σr_t / Σ|r_t|
J     = (Σ|r_t|)² / (N · Σr_t²)
DBF±  = D± · J
DBF   = |DBF±|
```

`D±` describe dirección firmada y cancelación. `J` es el índice de Jain
aplicado a las magnitudes y equivale a la fracción efectiva `N₂/N`. `DBF±` es
su producto firmado. Para una serie completamente nula, la implementación
define los tres valores como cero.

Con Sharpe periódico `S`, activo libre de riesgo igual a cero y desviación
estándar poblacional, se cumple la identidad exacta:

```text
DBF± = √J · S / √(1 + S²)
```

A igualdad de `J`, DBF es una transformación monótona y acotada de Sharpe.
Cualquier contenido incremental potencial reside en `J` y todavía no ha sido
validado fuera de muestra.

Cuando la varianza periódica es exactamente cero, Sharpe no está definido. Las
curvas deterministas unidireccionales se muestran como `∞`, y la identidad
Sharpe–J–DBF se interpreta en ese límite por continuidad cuando la varianza
tiende a cero.

## Python

```python
import numpy as np
from qinvia_direction_breadth_factor import dbf

pnls = np.array([120.0, -40.0, 90.0, 35.0])
resultado = dbf(pnls, initial_capital=100_000.0)

print(resultado)
```

La salida contiene `cagr`, `direction`, `breadth`, `dbf_signed` y `dbf`. El
paquete también expone `dbf_returns(log_returns)` si ya se dispone de
log-retornos.

## Qué describe y qué no describe

DBF describe el multiconjunto observado de contribuciones periódicas:

- signo y eficiencia direccional neta;
- cancelación entre movimientos positivos y negativos;
- breadth efectivo de magnitudes dentro del universo elegido.

DBF **no** mide orden temporal, drawdown, riesgo de cola, severidad económica
absoluta, persistencia, significación estadística ni alpha futuro. Una pérdida
suave del −0,05% y otra del −90% pueden compartir `DBF± = −1`; CAGR conserva la
diferencia económica.

La frecuencia, la ventana, los ceros y la elección entre PnL diario o por trade
forman parte del estimando y deben declararse previamente.

## Estado de la investigación

El repositorio establece una formulación, nomenclatura e implementación pública
y reproducible. No contiene la teoría del estimador, el witness de momentos,
la potencia estadística, la inferencia bajo dependencia ni el panel real fuera
de muestra reservados para el futuro paper.

No se afirma que DBF sustituya Sharpe, prediga retornos, sea inmune a
manipulación o sea novedoso en sus componentes. La contribución documentada es
la síntesis firmada, su nomenclatura, implementación e interpretación conjunta.

Nada de lo aquí publicado constituye asesoramiento de inversión.

## Estructura

```text
notebooks/     Notebooks ejecutados y reproducibles
src/           Implementación Python mínima de referencia
tests/         Tests algebraicos y de condiciones límite
```

## Ejecutar los tests

```bash
python -m pip install -r requirements.txt -r requirements_dev.txt
python -m pytest
```

Los notebooks requieren también los paquetes de
`requirements_notebook.txt`.

## Citación

Los metadatos están en [`CITATION.cff`](CITATION.cff). Para citar la versión
`v0.1.1`, debe usarse
[10.5281/zenodo.22179928](https://doi.org/10.5281/zenodo.22179928). El DOI de
concepto [10.5281/zenodo.22179927](https://doi.org/10.5281/zenodo.22179927)
agrupa la familia completa de versiones.

## Licencias

El software de referencia de `src/` y `tests/` se publica bajo la
[licencia MIT](licenses/mit.txt). Los archivos README, el changelog, los
metadatos de citación y los notebooks se publican bajo
[CC BY 4.0](licenses/cc_by_4_0.txt). El alcance exacto se define en el archivo
raíz [`LICENSE`](LICENSE).

GitHub conserva el registro técnico: código, notebooks, tests y metadatos de
citación. Las ediciones editoriales extensas viven en Qinvia. No se utilizan
workflows cloud automáticos; la verificación se ejecuta localmente.

