"""Genera un dashboard AUTONOMO: un solo archivo HTML con los datos incluidos.

Se abre con doble clic (file://) sin servidor, porque no necesita leer otros archivos.

Uso (desde la carpeta del proyecto, la que contiene 'docs'):
    python "generar_html_autonomo V1.py"
Resultado:
    dashboard_autonomo.html
"""
import json, pathlib, sys

AQUI = pathlib.Path(__file__).resolve().parent
DOCS = AQUI / "docs"
if not (DOCS / "index.html").exists():
    sys.exit("No encuentro docs/index.html. Ejecuta este script dentro de la carpeta del proyecto (la que contiene 'docs').")

ARCHIVOS = ["apps_dashboard.csv", "calidad_resumen.csv", "manifest.json"]   # los que lee el dashboard
datos = {}
for nombre in ARCHIVOS:
    ruta = DOCS / "data" / nombre
    if not ruta.exists():
        sys.exit(f"Falta docs/data/{nombre}. Ejecuta antes el pipeline (run_pipeline.py).")
    datos[nombre] = ruta.read_text(encoding="utf-8")

# "<\/" evita que un "</script>" dentro de los datos cierre la etiqueta antes de tiempo
incrustado = json.dumps(datos, ensure_ascii=False).replace("</", "<\\/")

# Reemplaza fetch() solo para esos 3 archivos: devuelve el texto incrustado en lugar de leerlo del disco.
shim = """<script>
/* Datos incrustados: permite abrir este HTML con doble clic (file://) sin servidor */
(function(){
  var DATOS = %s;
  var fetchReal = window.fetch ? window.fetch.bind(window) : null;
  window.fetch = function(url, opciones){
    var nombre = String(url).split('?')[0].split('/').pop();
    if (Object.prototype.hasOwnProperty.call(DATOS, nombre)) {
      return Promise.resolve(new Response(DATOS[nombre], {status: 200}));
    }
    return fetchReal ? fetchReal(url, opciones) : Promise.reject(new Error('fetch no disponible'));
  };
})();
</script>
""" % incrustado

html = (DOCS / "index.html").read_text(encoding="utf-8")
marca = "<script"
pos = html.find(marca)
assert pos != -1, "No encontre ninguna etiqueta <script> en index.html"
html = html[:pos] + shim + html[pos:]          # el shim va ANTES del script del dashboard

salida = AQUI / "dashboard_autonomo.html"
salida.write_text(html, encoding="utf-8")
print(f"Listo: {salida}  ({salida.stat().st_size/1024:,.0f} KB). Abrelo con doble clic.")
