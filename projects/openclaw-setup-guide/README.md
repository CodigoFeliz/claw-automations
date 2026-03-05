# Cómo instalé OpenClaw en una VM gratis (paso a paso)

## 📋 Requisitos
- VM Ubuntu 22.04 (DigitalOcean droplet $6/mes, o gratis en Oracle/Google Cloud)
- Docker + Docker Compose
- 2GB RAM mínimo

## 🚀 Paso 1: Actualizar sistema

```bash
sudo apt update && sudo apt upgrade -y
sudo reboot
```

## 🐳 Paso 2: Instalar Docker

```bash
# Remover versiones viejas
sudo apt remove docker docker-engine docker.io containerd runc

# Instalar dependencias
sudo apt install -y ca-certificates curl gnupg lsb-release

# Añadir GPG key de Docker
curl -fsSL https://download.docker.com/linux/ubuntu/gpg | sudo gpg --dearmor -o /usr/share/keyrings/docker-archive-keyring.gpg

# Repository
echo "deb [arch=$(dpkg --print-architecture) signed-by=/usr/share/keyrings/docker-archive-keyring.gpg] https://download.docker.com/linux/ubuntu $(lsb_release -cs) stable" | sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

# Instalar
sudo apt update
sudo apt install -y docker-ce docker-ce-cli containerd.io docker-compose-plugin
```

## ⚙️ Paso 3: Clonar OpenClaw

```bash
git clone https://github.com/openclaw/openclaw.git
cd openclaw
```

## 🔧 Paso 4: Configurar

Edita `docker-compose.yml` si es necesario (puertos, volúmenes).

## ▶️ Paso 5: Iniciar

```bash
docker compose up -d
```

## 📱 Paso 6: Conectar Telegram

1. BotFather → /newbot → sigue instrucciones
2. En admin panel de OpenClaw (localhost:8080) pega token
3. Escanea QR con tu teléfono

## 🎯 ¡Listo! Ahora tienes:
- WhatsApp automático
- Email integration
- Calendar sync
- Scripts automáticos
- Respuestas IA

## 💡 Troubleshooting común

**Error: "port already in use"**
```bash
sudo lsof -i:8080
sudo kill -9 PID
```

**Docker compose falla**
```bash
docker compose logs
# Revisar logs para ver qué falla
```

**Telegram no conecta**
- Verifica que el bot token sea correcto
- Revisa que el bot no esté bloqueado por @BotFather

---

## 📊 Costo total: $0 (con trial) o $6/mes (VM pequeña)

## ⏱️ Tiempo: ~45 minutos

**¿Preguntas?** Abre issue en este repo.
