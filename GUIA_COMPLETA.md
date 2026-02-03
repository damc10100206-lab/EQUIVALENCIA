# 🚀 GUÍA PASO A PASO: CÓMO PUBLICAR TU APLICACIÓN WEB

## ¿Qué vamos a hacer?
Convertir tu código de Google Colab en una aplicación web accesible desde cualquier navegador.

---

## OPCIÓN 1: STREAMLIT CLOUD (GRATIS Y MÁS FÁCIL) ⭐ RECOMENDADO

### Paso 1: Crear cuenta en GitHub
1. Ve a https://github.com
2. Haz clic en "Sign up" (Registrarse)
3. Completa el formulario:
   - Usuario: elige un nombre (ej: "tu-nombre-empleos")
   - Email: tu correo electrónico
   - Contraseña: crea una contraseña segura
4. Verifica tu email
5. **¡Listo!** Ya tienes GitHub

### Paso 2: Crear un repositorio (lugar donde guardarás tu código)
1. Una vez dentro de GitHub, haz clic en el botón verde "New" (o el ícono +)
2. Ponle un nombre a tu proyecto (ej: "analizador-empleos")
3. Marca la opción "Public" (público)
4. Marca "Add a README file"
5. Haz clic en "Create repository"

### Paso 3: Subir tus archivos a GitHub
1. En tu repositorio, haz clic en "Add file" → "Upload files"
2. Arrastra TODOS estos archivos que te voy a dar:
   - `app_completo.py` (el código principal)
   - `requirements.txt` (las dependencias)
   - `packages.txt` (paquetes del sistema)
   - `.streamlit/config.toml` (configuración)
3. Escribe un mensaje como "Primera versión" en el cuadro de abajo
4. Haz clic en "Commit changes" (guardar cambios)

### Paso 4: Crear cuenta en Streamlit Cloud
1. Ve a https://streamlit.io/cloud
2. Haz clic en "Sign up" (Registrarse)
3. **Importante:** Regístrate usando tu cuenta de GitHub (botón "Continue with GitHub")
4. Autoriza a Streamlit a acceder a tu GitHub
5. **¡Listo!** Ya tienes Streamlit Cloud

### Paso 5: Desplegar tu aplicación
1. Dentro de Streamlit Cloud, haz clic en "New app"
2. Selecciona:
   - Repository: tu-usuario/analizador-empleos
   - Branch: main
   - Main file path: app_completo.py
3. Haz clic en "Deploy!"
4. **Espera 5-10 minutos** mientras se instala todo
5. **¡LISTO!** Tu aplicación estará en: `https://tu-usuario-analizador-empleos.streamlit.app`

### 🎉 ¡FELICIDADES! Tu app ya está en línea

---

## OPCIÓN 2: RENDER (ALTERNATIVA GRATUITA)

### Paso 1-3: Igual que la Opción 1 (GitHub)

### Paso 4: Crear cuenta en Render
1. Ve a https://render.com
2. Haz clic en "Get Started"
3. Regístrate con GitHub
4. Autoriza a Render

### Paso 5: Crear Web Service
1. En Render, haz clic en "New +" → "Web Service"
2. Conecta tu repositorio de GitHub
3. Configura:
   - Name: analizador-empleos
   - Environment: Python 3
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `streamlit run app_completo.py --server.port=$PORT --server.address=0.0.0.0`
4. Selecciona el plan "Free"
5. Haz clic en "Create Web Service"
6. Espera 10-15 minutos

### 🎉 Tu app estará en: `https://analizador-empleos.onrender.com`

---

## ⚠️ LIMITACIONES DEL PLAN GRATUITO

### Streamlit Cloud (Recomendado):
✅ Más fácil de configurar
✅ Actualización automática cuando cambies el código
✅ 1GB de RAM
⚠️ La app se duerme después de 7 días sin uso
⚠️ Límite: 1 app privada, apps públicas ilimitadas

### Render:
✅ Fácil de usar
✅ Certificado SSL automático (https)
✅ 512MB de RAM
⚠️ La app se duerme después de 15 minutos sin uso
⚠️ Tarda ~30 segundos en despertar

---

## 🔄 CÓMO ACTUALIZAR TU APLICACIÓN

1. Ve a tu repositorio en GitHub
2. Haz clic en el archivo que quieres editar (ej: `app_completo.py`)
3. Haz clic en el ícono de lápiz (editar)
4. Haz los cambios
5. Haz clic en "Commit changes"
6. **¡Automáticamente se actualizará!** (espera 1-2 minutos)

---

## 🆘 SOLUCIÓN DE PROBLEMAS

### "ModuleNotFoundError"
- Revisa que `requirements.txt` esté completo
- Verifica que subiste todos los archivos

### "App no carga"
- Espera 10-15 minutos la primera vez
- Revisa los logs en Streamlit Cloud o Render

### "Out of memory"
- El modelo de IA es muy grande para el plan gratuito
- Solución: Usar un modelo más pequeño o pagar por más RAM

---

## 💰 ¿NECESITAS MÁS POTENCIA?

Si necesitas:
- Más memoria RAM
- Que no se duerma la app
- Procesamiento más rápido

Opciones de pago:
- **Streamlit Cloud**: $20/mes (1 app privada, 4GB RAM)
- **Render**: $7/mes (1GB RAM) o $25/mes (4GB RAM)
- **Railway**: Desde $5/mes según uso

---

## 📞 SOPORTE

Si tienes problemas:
1. Lee los mensajes de error
2. Revisa los logs en la plataforma
3. Consulta la documentación:
   - Streamlit: https://docs.streamlit.io
   - Render: https://render.com/docs

---

## ✅ CHECKLIST FINAL

Antes de desplegar, asegúrate de tener:
- [ ] Cuenta de GitHub creada
- [ ] Repositorio creado
- [ ] Archivos subidos:
  - [ ] app_completo.py
  - [ ] requirements.txt
  - [ ] packages.txt
  - [ ] .streamlit/config.toml
- [ ] Cuenta de Streamlit Cloud (o Render)
- [ ] Aplicación desplegada

---

## 🎯 RESULTADO FINAL

Tu aplicación será accesible desde:
- Cualquier navegador (Chrome, Firefox, Safari, etc.)
- Cualquier dispositivo (PC, tablet, móvil)
- Cualquier lugar del mundo

**URL de ejemplo:**
`https://tu-usuario-analizador-empleos.streamlit.app`

**¡Comparte esta URL con quien quieras!**
