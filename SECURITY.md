# 🔒 Guía de Seguridad - API Keys

## ✅ Configuración Segura Implementada

### 1. Variables de Entorno (.env)
- ✅ API keys almacenadas en archivo `.env`
- ✅ Archivo `.env` NUNCA se commitea a git
- ✅ Código usa `os.getenv()` para leer las keys

### 2. Protección con .gitignore
- ✅ `.env` está en `.gitignore`
- ✅ Previene commits accidentales de credenciales
- ✅ Protege también archivos temporales y caches

### 3. Template Seguro (.env.example)
- ✅ Provee estructura sin credenciales reales
- ✅ Seguro para compartir y commitear
- ✅ Documenta qué variables se necesitan

### 4. Validación en Código
- ✅ El agente verifica que exista la API key
- ✅ Mensaje de error claro si falta la configuración
- ✅ Falla rápido antes de hacer llamadas al API

## 🚀 Cómo Configurar (Primera Vez)

```bash
# 1. Copia el template
cp .env.example .env

# 2. Edita .env y agrega tu API key real
nano .env  # o usa tu editor favorito

# 3. Verifica que funciona
cd src
python example.py
```

## ⚠️ Qué NUNCA Hacer

### ❌ NO hardcodear API keys en el código
```python
# MAL - NUNCA hagas esto
openai_api_key = "sk-proj-abc123..."
```

### ❌ NO commitear el archivo .env
```bash
# MAL - NUNCA hagas esto
git add .env
git commit -m "Adding config"
```

### ❌ NO compartir tu .env file
- No lo envíes por email
- No lo subas a GitHub/GitLab
- No lo compartas en chats públicos
- No lo incluyas en screenshots

## ✅ Qué SÍ Hacer

### ✅ Usar variables de entorno
```python
# BIEN - Siempre usa esto
import os
from dotenv import load_dotenv

load_dotenv()
api_key = os.getenv("OPENAI_API_KEY")
```

### ✅ Verificar antes de commitear
```bash
# Verifica que .env no esté staged
git status

# Si aparece .env, NO lo commitees
# Asegúrate que esté en .gitignore
```

### ✅ Compartir el .env.example
```bash
# BIEN - Este archivo SÍ se puede compartir
git add .env.example
git commit -m "Add environment template"
```

## 🔍 Verificación de Seguridad

### Checklist antes de hacer commit:

- [ ] `.env` está en `.gitignore`
- [ ] `.env` NO aparece en `git status`
- [ ] Código usa `os.getenv()` no strings hardcodeados
- [ ] `.env.example` no contiene keys reales
- [ ] Virtual environment (venv/) está en `.gitignore`

### Comando rápido de verificación:
```bash
# Verifica que .env esté ignorado
git check-ignore .env
# Debería responder: .env

# Verifica que no haya keys en el código
grep -r "sk-" src/*.py
# No debería encontrar nada
```

## 🆘 Si Accidentalmente Commiteaste tu API Key

### Pasos inmediatos:

1. **Revoca la API key comprometida**
   - Ve a https://platform.openai.com/api-keys
   - Elimina la key expuesta
   - Genera una nueva key

2. **Actualiza tu .env local**
   ```bash
   # Edita .env con la nueva key
   nano .env
   ```

3. **Limpia el historial de git (si es necesario)**
   ```bash
   # ADVERTENCIA: Esto reescribe el historial
   git filter-branch --force --index-filter \
     "git rm --cached --ignore-unmatch .env" \
     --prune-empty --tag-name-filter cat -- --all
   ```

4. **Fuerza push (solo si es tu repo personal)**
   ```bash
   git push origin --force --all
   ```

## 📚 Recursos Adicionales

- [OpenAI API Key Best Practices](https://platform.openai.com/docs/guides/production-best-practices)
- [GitHub: Removing sensitive data](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/removing-sensitive-data-from-a-repository)
- [python-dotenv Documentation](https://pypi.org/project/python-dotenv/)

## 💡 Tip: Variables de Entorno en Producción

Para producción, considera usar servicios de gestión de secretos:
- AWS Secrets Manager
- Azure Key Vault
- Google Cloud Secret Manager
- HashiCorp Vault

---

**Recuerda**: La seguridad de tus API keys es tu responsabilidad. ¡Protégelas siempre! 🔐
