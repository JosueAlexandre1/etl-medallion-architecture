#!/usr/bin/env bash
# wait-for-it.sh
# Aguarda um host e porta ficarem disponíveis

set -e

HOST="$1"
PORT="$2"
shift 2
CMD="$@"

if [ -z "$HOST" ] || [ -z "$PORT" ]; then
  echo "Usage: $0 host port [command]"
  exit 1
fi

echo "Aguardando $HOST:$PORT..."

while ! nc -z "$HOST" "$PORT"; do
  sleep 1
done

echo "$HOST:$PORT está disponível!"
exec $CMD
