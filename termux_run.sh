#!/data/data/com.termux/files/usr/bin/bash
# Termux: tunnel + bot bir buyruqda. Ishlatish: bash termux_run.sh
cd "$(dirname "$0")" || exit 1
[ -f .env ] || { echo "❌ .env topilmadi. Avval: cp .env.example .env && nano .env"; exit 1; }
mkdir -p data
PORT=$(grep -E '^PORT=' .env | cut -d= -f2 | tr -d '\r'); PORT=${PORT:-8080}
pkill -f "cloudflared tunnel" 2>/dev/null; pkill -f "localhost.run" 2>/dev/null
: > data/tunnel.log
if command -v cloudflared >/dev/null 2>&1; then
  echo "▶ Tunnel: cloudflared"
  cloudflared tunnel --url "http://localhost:$PORT" --no-autoupdate > data/tunnel.log 2>&1 &
  RE='https://[a-z0-9-]*\.trycloudflare\.com'
elif command -v ssh >/dev/null 2>&1; then
  echo "▶ Tunnel: ssh (localhost.run)"
  ssh -T -o StrictHostKeyChecking=accept-new -o ServerAliveInterval=30 -o ExitOnForwardFailure=yes \
      -R "80:localhost:$PORT" nokey@localhost.run > data/tunnel.log 2>&1 &
  RE='https://[a-z0-9]*\.lhr\.life'
else
  echo "❌ Na cloudflared, na ssh bor. Bajaring: pkg install -y openssh"; exit 1
fi
TPID=$!
trap 'kill $TPID 2>/dev/null' EXIT
URL=""
for i in $(seq 1 60); do
  URL=$(grep -o "$RE" data/tunnel.log | head -1)
  [ -n "$URL" ] && break
  sleep 1
done
[ -z "$URL" ] && { echo "❌ Tunnel manzili olinmadi:"; tail -8 data/tunnel.log; exit 1; }
export PUBLIC_URL="$URL"
echo "✅ Backend manzili: $PUBLIC_URL"
termux-wake-lock 2>/dev/null
export AIOHTTP_NO_EXTENSIONS=1 MULTIDICT_NO_EXTENSIONS=1 YARL_NO_EXTENSIONS=1 FROZENLIST_NO_EXTENSIONS=1
python -m app.main
