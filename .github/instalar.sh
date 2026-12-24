#!/bin/bash
# Instala paquetes del sistema sin quedarse colgado: a veces el espejo de Ubuntu no responde. Uso: bash .github/instalar.sh ffmpeg ...
# Cada intento fallido pasa a otro espejo (queda puesto para lo que instale después playwright).
O="-o Acquire::http::Timeout=20 -o Acquire::https::Timeout=20 -o Acquire::Retries=2 -o DPkg::Lock::Timeout=60"
ESPEJOS=("" "http://archive.ubuntu.com/ubuntu" "http://mirrors.edge.kernel.org/ubuntu" "http://us.archive.ubuntu.com/ubuntu")
sudo rm -f /etc/apt/sources.list.d/{microsoft-prod,azure-cli,google-chrome}* 2>/dev/null   # repositorios que no usamos: menos para esperar
for i in 0 1 2 3; do
  E="${ESPEJOS[$i]}"
  if [ -n "$E" ]; then
    echo "espejo: $E"
    [ -f /etc/apt/apt-mirrors.txt ] && echo "$E/" | sudo tee /etc/apt/apt-mirrors.txt >/dev/null
    sudo sed -i -E "s#https?://[a-z0-9.-]+/ubuntu/?#$E/#g" /etc/apt/sources.list /etc/apt/sources.list.d/ubuntu.sources 2>/dev/null
  fi
  sudo timeout -k 10 90 apt-get $O update -qq
  sudo DEBIAN_FRONTEND=noninteractive timeout -k 10 240 apt-get $O install -y -qq "$@" >/dev/null && exit 0
  echo "instalar: intento $((i + 1)) sin éxito"
  sudo dpkg --configure -a
  sleep 5
done
exit 1
