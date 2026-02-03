# 📊 Analizador de Equivalencia de Empleos - Aplicación Web

## 🎯 ¿Qué es esto?

Esta es tu aplicación de análisis de equivalencia de empleos, ahora accesible desde cualquier navegador web.

---

## 🚀 INICIO RÁPIDO (5 PASOS SIMPLES)

### 1️⃣ Crea una cuenta en GitHub
- Ve a: https://github.com/signup
- Registr con tu email
- Verifica tu correo

### 2️⃣ Crea una cuenta en Streamlit Cloud
- Ve a: https://streamlit.io/cloud
- Haz clic en "Sign in" → "Continue with GitHub"
- Autoriza el acceso

### 3️⃣ Sube tu código a GitHub
Opción A - **Interfaz Web** (más fácil):
1. En GitHub, clic en "+" → "New repository"
2. Nombre: `analizador-empleos`
3. Marca "Public" y "Add README"
4. Clic "Create repository"
5. Clic "Add file" → "Upload files"
6. Arrastra el archivo `codigo_empleos_equivalentes_CORREGIDO.ipynb`
7. Escribe "Código inicial" y clic "Commit"

Opción B - **GitHub Desktop** (más profesional):
1. Descarga: https://desktop.github.com
2. Instala y abre
3. File → New Repository
4. Nombre: `analizador-empleos`
5. Local Path: donde guardaste los archivos
6. Create Repository
7. Publish repository

### 4️⃣ Convierte el Notebook a Python
**IMPORTANTE**: Streamlit no puede correr notebooks (.ipynb) directamente.

Tienes 2 opciones:

**Opción A - Usar Colab para convertir:**
1. Abre tu notebook en Colab
2. File → Download → Download .py
3. Renombra el archivo a `app.py`
4. Sube `app.py` a tu repositorio de GitHub

**Opción B - Yo te ayudo (MÁS FÁCIL):**
Te voy a crear un archivo ya convertido que solo tienes que subir.

### 5️⃣ Despliega en Streamlit Cloud
1. En Streamlit Cloud, clic "New app"
2. Selecciona tu repositorio
3. Main file: `app.py`
4. Clic "Deploy"
5. **¡Espera 10 minutos!**

---

## 📦 ARCHIVOS QUE NECESITAS

Debes tener estos archivos en tu repositorio de GitHub:

```
tu-repositorio/
├── app.py                    (tu código convertido)
├── requirements.txt          (dependencias)
├── packages.txt              (opcional)
└── .streamlit/
    └── config.toml          (configuración visual)
```

---

## 📝 CONTENIDO DE requirements.txt

Crea un archivo llamado `requirements.txt` con este contenido:

```
streamlit
pandas
numpy
openpyxl
reportlab
sentence-transformers
unidecode
spacy
torch
matplotlib
seaborn
scikit-learn
```

---

## ⚙️ CONTENIDO DE packages.txt

Crea un archivo llamado `packages.txt` con:

```
python3-dev
build-essential
```

---

## 🎨 CONTENIDO DE .streamlit/config.toml

Crea una carpeta `.streamlit` y dentro un archivo `config.toml`:

```toml
[theme]
primaryColor = "#90caf9"
backgroundColor = "#1e1e1e"
secondaryBackgroundColor = "#2a2a2a"
textColor = "#e0e0e0"
```

---

## ⚠️ PROBLEMAS COMUNES

### Error: "No module named 'streamlit'"
**Solución**: Asegúrate de que `requirements.txt` está en la raíz del repositorio

### Error: "File not found: app.py"
**Solución**: El archivo debe llamarse exactamente `app.py` y estar en la raíz

### La app está muy lenta
**Causa**: Los modelos de IA son pesados
**Solución Temporal**: Espera, la primera carga tarda ~10 min
**Solución Permanente**: Paga por más RAM ($20/mes)

### "Out of memory"
**Causa**: Plan gratuito tiene solo 1GB RAM
**Solución**: 
1. Usa modelos más pequeños
2. Paga plan de $20/mes (4GB RAM)

---

## 💡 DIFERENCIAS ENTRE COLAB Y WEB

| Característica | Google Colab | Streamlit Web |
|---|---|---|
| Interfaz | Notebooks | Aplicación web |
| Widgets | ipywidgets | Streamlit widgets |
| Archivos | files.download() | st.download_button() |
| Ejecución | Celdas | Completo |
| Persistencia | Temporal | Permanente |

---

## 🔄 CAMBIOS NECESARIOS EN EL CÓDIGO

Si conviertes manualmente, necesitas cambiar:

```python
# ❌ COLAB (NO funciona en web)
from google.colab import files
import ipywidgets as widgets
from IPython.display import display

# ✅ STREAMLIT (funciona en web)
import streamlit as st
# No necesitas importar widgets
```

```python
# ❌ COLAB
uploaded = files.upload()

# ✅ STREAMLIT
uploaded_file = st.file_uploader("Cargar Excel", type=['xlsx'])
```

```python
# ❌ COLAB
files.download(filename)

# ✅ STREAMLIT
with open(filename, 'rb') as f:
    st.download_button("Descargar", f, file_name=filename)
```

---

## 📞 ¿NECESITAS AYUDA?

### Opción 1: Documentación Oficial
- Streamlit: https://docs.streamlit.io
- Deployment: https://docs.streamlit.io/streamlit-community-cloud

### Opción 2: Videos Tutorial
- YouTube: "Deploy Streamlit app"  
- YouTube: "Streamlit tutorial español"

### Opción 3: Comunidad
- Forum Streamlit: https://discuss.streamlit.io
- Stack Overflow: tag [streamlit]

---

## 💰 COSTOS

### GRATIS (lo que tienes ahora):
- ✅ 1 app pública
- ✅ 1GB RAM
- ✅ Actualizaciones automáticas
- ⚠️ Se duerme si no se usa por 7 días
- ⚠️ Límite de recursos

### PAGADO ($20/mes):
- ✅ Apps privadas ilimitadas
- ✅ 4GB RAM
- ✅ Nunca se duerme
- ✅ Soporte prioritario

---

## ✅ CHECKLIST ANTES DE PUBLICAR

- [ ] Cuenta GitHub creada
- [ ] Cuenta Streamlit Cloud creada  
- [ ] Repositorio creado
- [ ] Código convertido a .py
- [ ] Archivo requirements.txt creado
- [ ] Archivos subidos a GitHub
- [ ] App desplegada en Streamlit Cloud
- [ ] App funciona correctamente

---

## 🎉 ¡LISTO!

Tu app estará disponible en:
```
https://[tu-usuario]-analizador-empleos.streamlit.app
```

**Comparte esta URL con quien quieras** 🚀

---

## 📧 Nota Final

Este README asume que NO sabes programar. Si tienes dudas:
1. Lee paso a paso
2. Sigue el orden exacto
3. No te saltes pasos
4. Si falla, revisa los "Problemas Comunes"

**¡Éxito con tu aplicación!** 🎯
