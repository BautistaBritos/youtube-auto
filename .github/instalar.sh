#!/bin/bash
# Instala paquetes del sistema sin quedarse colgado: a veces el espejo de Ubuntu no responde. Uso: bash .github/instalar.sh ffmpeg ...
O="-o Acquire::http::Timeout=20 -o Acquire::https::Timeout=20 -o Acquire::Retries=2 -o DPkg::Lock::Timeout=60"
for i in 1 2 3; do
  sudo timeout -k 10 120 apt-get $O update -qq
  sudo DEBIAN_FRONTEND=noninteractive timeout -k 10 240 apt-get $O install -y -qq "$@" >/dev/null && exit 0
  echo "instalar: intento $i sin éxito"
  sudo dpkg --configure -a
  sleep 5
done
exit 1
