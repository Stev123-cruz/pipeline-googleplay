# Pipeline de datos end-to-end: Apps de Google Play

Kaggle API -> limpieza y normalización en notebooks -> SQLite y Excel -> dashboard HTML con carga dinámica (GitHub Pages).

Dataset: [lava18/google-play-store-apps](https://www.kaggle.com/datasets/lava18/google-play-store-apps) (10,841 filas de origen; 7,637 apps tras la limpieza). Datos hasta 2018.

## Estructura
| Carpeta | Contenido |
|---|---|
| `notebooks/` | 01 extracción · 02 limpieza y normalización · 03 modelado y almacenamiento · 04 KPIs y exportación web |
| `data/raw/` | dato crudo y `_extraction_log.json` (linaje, SHA-256) |
| `data/clean/` | `apps_limpias.csv` y reportes de calidad |
| `data/warehouse/` | `googleplay.db` (SQLite con PK/FK/CHECK) y `googleplay_tablas.xlsx` |
| `data/figures/` | gráficos PNG generados por los notebooks |
| `img/` | diagramas (arquitectura, modelo, cascada) que se muestran dentro de los notebooks |
| `docs/` | sitio de GitHub Pages: `index.html` + `data/` (lo que lee el dashboard) |

## Ejecutar
```bash
pip install -r requirements.txt
python run_pipeline.py                 # corre los 4 notebooks en orden
python -m http.server 8000 -d docs     # ver el dashboard en http://localhost:8000
```
En Google Colab: sube la carpeta completa y ejecuta los notebooks en orden (01 a 04).
El notebook 01 usa la API de Kaggle y, si no hay acceso, la copia de `data/raw/` (lo deja registrado en el log).

## Publicar en GitHub Pages
1. Crea un repositorio y súbelo: `git remote add origin https://github.com/USUARIO/REPO.git && git push -u origin main`
2. Settings → Pages → Deploy from a branch → `main` / carpeta `/docs`.
3. La URL será `https://USUARIO.github.io/REPO/`.

Para actualizar: reejecuta el pipeline, haz commit de `docs/data/` y push.


El dashboard tiene seis páginas (Resumen, Categorías, Gratis vs pago, Calificación y tamaño, Explorador de apps y Calidad de datos), con filtros compartidos.
