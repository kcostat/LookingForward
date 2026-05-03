#!/bin/bash
# Monitora download do ControlNet, depois processa as fotos da Lira

CONTROLNET="$HOME/ComfyUI/models/controlnet/control_openpose.pth"
CONTROLNET_SIZE=1400000000  # 1.4GB

PYTHON="/opt/homebrew/bin/python3.11"
LOG="$HOME/Desktop/lira_auto.log"

echo "$(date) - Aguardando ControlNet terminar..." | tee "$LOG"

while true; do
    cn=$(stat -f%z "$CONTROLNET" 2>/dev/null || echo 0)
    echo "$(date) - ControlNet: $(($cn/1024/1024))MB / 1400MB" | tee -a "$LOG"

    if [ "$cn" -gt "$CONTROLNET_SIZE" ]; then
        echo "$(date) - ✅ ControlNet completo!" | tee -a "$LOG"
        break
    fi
    sleep 30
done

# Aguarda ComfyUI estar pronto
echo "$(date) - Verificando ComfyUI..." | tee -a "$LOG"
for i in $(seq 1 30); do
    if curl -s http://127.0.0.1:8188/system_stats > /dev/null 2>&1; then
        echo "$(date) - ✅ ComfyUI pronto!" | tee -a "$LOG"
        break
    fi
    echo "$(date) - Aguardando ComfyUI... ($i/30)" | tee -a "$LOG"
    sleep 10
done

# Processa as fotos
echo "$(date) - Iniciando processamento..." | tee -a "$LOG"
"$PYTHON" "$HOME/Desktop/lira_process.py" 2>&1 | tee -a "$LOG"

echo "$(date) - ✅ TUDO PRONTO!" | tee -a "$LOG"
osascript -e 'display notification "Vídeos da Lira prontos! ~/Desktop/Lira Output" with title "ComfyUI" sound name "Glass"'
