"""
Script para convertir el notebook de Colab a aplicación Streamlit
Ejecuta este script para generar app.py automáticamente
"""

import json
import re

print("🔄 Convirtiendo notebook a Streamlit...")
print("=" * 60)

# Leer el notebook
with open('codigo_empleos_equivalentes_CORREGIDO.ipynb', 'r', encoding='utf-8') as f:
    notebook = json.load(f)

# Extraer código principal
codigo_original = None
for cell in notebook['cells']:
    if cell['cell_type'] == 'code':
        source = ''.join(cell['source'])
        if 'import pandas' in source and 'def comparar_salarios' in source:
            codigo_original = source
            break

if not codigo_original:
    print("❌ Error: No se encontró el código principal")
    exit(1)

print(f"✅ Código extraído: {len(codigo_original)} caracteres")

# Realizar conversiones
codigo_streamlit = codigo_original

# 1. Reemplazar imports de Colab por Streamlit
codigo_streamlit = re.sub(
    r'from google\.colab import files',
    '# Reemplazado: from google.colab import files',
    codigo_streamlit
)

codigo_streamlit = re.sub(
    r'import ipywidgets as widgets.*?\n',
    'import streamlit as st\n',
    codigo_streamlit
)

codigo_streamlit = re.sub(
    r'from IPython\.display import.*?\n',
    '# Reemplazado: IPython imports\n',
    codigo_streamlit
)

# 2. Agregar header de Streamlit al inicio
header_streamlit = '''"""
Analizador de Equivalencia de Empleos
Aplicación Web con Streamlit
"""

import streamlit as st

# Configuración de la página
st.set_page_config(
    page_title="Analizador de Equivalencia de Empleos",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Título principal
st.title("📊 Analizador de Equivalencia de Empleos")
st.markdown("---")

'''

codigo_streamlit = header_streamlit + codigo_streamlit

# 3. Comentar código de widgets de Colab
codigo_streamlit = re.sub(
    r'(upload_btn = widgets\.FileUpload.*?)(\n)',
    r'# COLAB: \1\2',
    codigo_streamlit
)

codigo_streamlit = re.sub(
    r'(display\(.*?\))',
    r'# COLAB: \1',
    codigo_streamlit
)

# 4. Agregar mensaje de advertencia
advertencia = '''

# ⚠️ NOTA IMPORTANTE:
# Este código ha sido PARCIALMENTE convertido de Colab a Streamlit.
# Necesitarás hacer ajustes manuales adicionales, específicamente:
#
# 1. Reemplazar widgets de ipywidgets por componentes de Streamlit:
#    - widgets.FileUpload() → st.file_uploader()
#    - widgets.Dropdown() → st.selectbox()
#    - widgets.Checkbox() → st.checkbox()
#    - widgets.Button() → st.button()
#
# 2. Reemplazar display() por st.write() o st.dataframe()
#
# 3. Reemplazar files.download() por st.download_button()
#
# 4. Crear una interfaz web adecuada usando st.sidebar, st.columns, etc.
#
# Para ayuda, consulta: https://docs.streamlit.io

'''

codigo_streamlit += advertencia

# Guardar el resultado
with open('app.py', 'w', encoding='utf-8') as f:
    f.write(codigo_streamlit)

print("\n✅ Conversión completada!")
print(f"📄 Archivo generado: app.py")
print(f"📊 Tamaño: {len(codigo_streamlit)} caracteres")
print("\n⚠️  IMPORTANTE:")
print("   Este es un PRIMER PASO de conversión automática.")
print("   Necesitarás hacer ajustes manuales para que funcione completamente.")
print("\n📖 Lee el README.md para los siguientes pasos.")
print("=" * 60)
