#!/usr/bin/env python3
"""
Baixa todas as músicas do perfil Suno em WAV
Organiza por ordem de criação em ~/Music/Sound/Suno
"""

import os, requests, json, time
from datetime import datetime

USERNAME = "technicalrenaissance615"
OUTPUT_DIR = os.path.expanduser("~/Music/Sound/Suno")
os.makedirs(OUTPUT_DIR, exist_ok=True)

SESSION_TOKEN = "eyJhbGciOiJSUzI1NiIsImtpZCI6InN1bm8tYXBpLXJzMjU2LWtleS0xIiwidHlwIjoiSldUIn0.eyJzdW5vLmNvbS9jbGFpbXMvdXNlcl9pZCI6Ijk5NmExZjE5LWVhNmMtNDZkNC1hZDM1LTEzNDU1ZDQxOTM2YyIsImh0dHBzOi8vc3Vuby5haS9jbGFpbXMvY2xlcmtfaWQiOiJ1c2VyXzJlTURReld6SVJiWDFWd1ViaUhsa1IwWlp0NyIsInN1bm8uY29tL2NsYWltcy90b2tlbl90eXBlIjoiYWNjZXNzIiwic3Vuby9kaWQiOjQ3NTAxNDMsImV4cCI6MTc3NzYyNDE4MywiYXVkIjoic3Vuby1hcGkiLCJzdWIiOiJ1c2VyXzJlTURReld6SVJiWDFWd1ViaUhsa1IwWlp0NyIsImF6cCI6Imh0dHBzOi8vc3Vuby5jb20iLCJmdmEiOlswLC0xXSwiaWF0IjoxNzc3NjIwNTgzLCJpc3MiOiJodHRwczovL2F1dGguc3Vuby5jb20iLCJqaXQiOiIwOWUzYmMyMy1iYTU2LTQwYmYtYWVmNy0wMzg1M2IwNmQ0ZDYiLCJwbGFuIjoiM2VhZWJlZjMtZWY0Ni00NDZhLTkzMWMtM2Q1MGNkMTUxNGYxOm1vbnRoOiIsInN1bm8vam9pbmVkIjoxNzExNzA1NTQzLCJzaWQiOiJzZXNzaW9uX2VjNGI0NmY4Y2Y0OTBiYzExYzk5NTciLCJzdW5vLmNvbS9jbGFpbXMvZW1haWwiOiJrY29zdGF0b0BnbWFpbC5jb20iLCJodHRwczovL3N1bm8uYWkvY2xhaW1zL2VtYWlsIjoia2Nvc3RhdG9AZ21haWwuY29tIiwic3Vuby9oYW5kbGUiOiJ0ZWNobmljYWxyZW5haXNzYW5jZTYxNSIsInN1bm8vdXNlcl9pZCI6Ijc4OTk2OTgiLCJzdW5vL3VzZXJuYW1lIjoia2Nvc3RhdG9AZ21haWwuY29tIn0.kpci6_aflcMKJYz51qi4i-kSMGm6VnMGGcvVgU50izAc1n8dpFdvzoT6iYVFSire6-pWfYkHYKG8gECihU839cjokDGj9Wh4lXYUOiGPTrAb9Rqkn-_PVHQWePx_prD3udLn2TFdzitz2cSIGF81FeqFDcZq147gau1kLDSurunR_GOxwdrCnHkgmIiXIn-tEG_uhWVfkNLlhqZ9ar-0ISd7rzQvI3qCdJD0IcDJtKZ18Hh8e5gjlOqQ7lA82jkIED7eMzKv8WmDjob3v2rtNjpPu0LJ7iwWQ3noDFlyJenjWCpoQhvLQSX5Z_TjPyF4MNnSR-SJkYEIooW4uT9PkQ"

HEADERS = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/147.0.0.0 Safari/537.36",
    "Accept": "application/json",
    "Referer": "https://suno.com",
    "Authorization": f"Bearer {SESSION_TOKEN}",
    "Cookie": f"__session={SESSION_TOKEN}",
}

def get_songs(username):
    """Busca todas as músicas via API autenticada do Suno"""
    songs = []
    page = 0

    while True:
        # API autenticada — retorna músicas privadas também
        url = f"https://studio-api.suno.ai/api/feed/v2?user_handle={username}&page={page}"
        try:
            r = requests.get(url, headers=HEADERS, timeout=15)
            if r.status_code == 401:
                # Tenta endpoint alternativo
                url2 = f"https://studio-api.suno.ai/api/clips/search/?user_handle={username}&page={page}&page_size=20"
                r = requests.get(url2, headers=HEADERS, timeout=15)
            data = r.json()
        except Exception as e:
            print(f"Erro na página {page}: {e}")
            break

        clips = data.get("clips", [])
        if not clips:
            break

        songs.extend(clips)
        print(f"  Página {page}: {len(clips)} músicas")

        if not data.get("has_more", False):
            break
        page += 1
        time.sleep(0.5)

    return songs

def download_wav(song, index, total):
    """Baixa uma música em WAV"""
    title = song.get("title", "untitled").strip()
    song_id = song.get("id", "")
    created_at = song.get("created_at", "")
    
    # Limpa o nome do arquivo
    safe_title = "".join(c for c in title if c.isalnum() or c in " -_").strip()
    safe_title = safe_title[:60] if safe_title else f"track_{song_id[:8]}"
    
    # Nome com número de ordem
    filename = f"{index:03d} - {safe_title}.wav"
    filepath = os.path.join(OUTPUT_DIR, filename)
    
    if os.path.exists(filepath):
        print(f"  [{index}/{total}] Já existe: {filename}")
        return True
    
    # URL do áudio WAV
    audio_url = song.get("audio_url", "")
    if not audio_url:
        # Tenta URL alternativa
        audio_url = f"https://cdn1.suno.ai/{song_id}.wav"
    
    # Troca mp3 por wav se necessário
    if audio_url.endswith(".mp3"):
        audio_url = audio_url.replace(".mp3", ".wav")
    
    try:
        print(f"  [{index}/{total}] Baixando: {filename}")
        r = requests.get(audio_url, headers=HEADERS, timeout=60, stream=True)
        
        if r.status_code == 200:
            with open(filepath, 'wb') as f:
                for chunk in r.iter_content(chunk_size=8192):
                    f.write(chunk)
            size = os.path.getsize(filepath) / 1024 / 1024
            print(f"    ✅ {size:.1f}MB")
            return True
        else:
            # Tenta mp3 se wav não existir
            mp3_url = audio_url.replace(".wav", ".mp3")
            r2 = requests.get(mp3_url, headers=HEADERS, timeout=60, stream=True)
            if r2.status_code == 200:
                mp3_path = filepath.replace(".wav", ".mp3")
                with open(mp3_path, 'wb') as f:
                    for chunk in r2.iter_content(chunk_size=8192):
                        f.write(chunk)
                size = os.path.getsize(mp3_path) / 1024 / 1024
                print(f"    ✅ MP3 {size:.1f}MB (WAV não disponível)")
                return True
            else:
                print(f"    ❌ Erro {r.status_code}")
                return False
    except Exception as e:
        print(f"    ❌ {e}")
        return False

def main():
    print("=" * 55)
    print(f"SUNO DOWNLOADER - @{USERNAME}")
    print(f"Destino: {OUTPUT_DIR}")
    print("=" * 55)
    
    print("\n📡 Buscando músicas...")
    songs = get_songs(USERNAME)
    
    if not songs:
        print("❌ Nenhuma música encontrada.")
        print("   O perfil pode ser privado ou a API mudou.")
        return
    
    # Ordena por data de criação (mais antiga primeiro)
    songs.sort(key=lambda x: x.get("created_at", ""))
    
    print(f"\n🎵 {len(songs)} músicas encontradas")
    print(f"📅 Primeira: {songs[0].get('created_at','?')[:10]}")
    print(f"📅 Última:   {songs[-1].get('created_at','?')[:10]}")
    print("\n⬇️  Iniciando downloads...\n")
    
    ok = 0
    for i, song in enumerate(songs, 1):
        if download_wav(song, i, len(songs)):
            ok += 1
        time.sleep(0.3)
    
    print(f"\n{'='*55}")
    print(f"✅ {ok}/{len(songs)} músicas baixadas")
    print(f"📂 {OUTPUT_DIR}")
    print("=" * 55)
    
    os.system('osascript -e \'display notification "Download Suno concluído!" with title "Suno" sound name "Glass"\'')

if __name__ == "__main__":
    main()
