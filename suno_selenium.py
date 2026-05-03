#!/usr/bin/env python3
"""
Baixa todas as músicas do Suno automaticamente usando Selenium
Usa o Chrome já logado — não precisa de senha
"""

import os, time, glob
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import subprocess

OUTPUT_DIR = os.path.expanduser("~/Music/Sound/Suno")
os.makedirs(OUTPUT_DIR, exist_ok=True)

# Usa o perfil do Chrome já logado
CHROME_PROFILE = os.path.expanduser("~/Library/Application Support/Google/Chrome")

def setup_driver():
    options = Options()
    # Sessão limpa sem perfil — evita conflito
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--disable-gpu")
    options.add_argument("--remote-debugging-port=9222")
    
    # Configura download automático para a pasta Suno
    prefs = {
        "download.default_directory": OUTPUT_DIR,
        "download.prompt_for_download": False,
        "download.directory_upgrade": True,
    }
    options.add_experimental_option("prefs", prefs)
    
    driver_path = "/Users/kikocostato/.wdm/drivers/chromedriver/mac64/147.0.7727.117/chromedriver-mac-arm64/chromedriver"
    driver = webdriver.Chrome(service=Service(driver_path), options=options)
    return driver

def wait_for_download(directory, timeout=60):
    """Aguarda o download terminar"""
    start = time.time()
    while time.time() - start < timeout:
        # Verifica se tem arquivo .crdownload (download em andamento)
        crdownloads = glob.glob(os.path.join(directory, "*.crdownload"))
        if not crdownloads:
            return True
        time.sleep(1)
    return False

def download_all_songs(driver):
    print("📡 Abrindo Suno...")
    driver.get("https://suno.com/sign-in")
    
    print("⏳ Faça login no Suno e depois pressione Enter aqui...")
    input("Pressione Enter após fazer login no Suno: ")
    
    driver.get("https://suno.com/library")
    time.sleep(3)
    
    wait = WebDriverWait(driver, 15)
    
    downloaded = 0
    page = 0
    
    while True:
        print(f"\n📄 Página {page + 1}...")
        time.sleep(2)
        
        # Pega todos os botões de 3 pontinhos (more options)
        try:
            more_buttons = driver.find_elements(By.CSS_SELECTOR, 
                "button[aria-label='More options'], button[data-context-menu-trigger='true']")
        except:
            more_buttons = []
        
        if not more_buttons:
            print("  Nenhuma música encontrada nesta página")
            break
        
        print(f"  {len(more_buttons)} músicas encontradas")
        
        for i, btn in enumerate(more_buttons):
            try:
                # Scroll até o botão
                driver.execute_script("arguments[0].scrollIntoView(true);", btn)
                time.sleep(0.5)
                
                # Clica nos 3 pontinhos
                btn.click()
                time.sleep(1)
                
                # Procura opção de download no menu
                download_option = None
                menu_items = driver.find_elements(By.CSS_SELECTOR, 
                    "[role='menuitem'], [data-radix-collection-item]")
                
                for item in menu_items:
                    text = item.text.lower()
                    if 'download' in text or 'baixar' in text:
                        download_option = item
                        break
                
                if download_option:
                    download_option.click()
                    time.sleep(0.5)
                    
                    # Verifica se aparece submenu (WAV/MP3)
                    sub_items = driver.find_elements(By.CSS_SELECTOR,
                        "[role='menuitem']")
                    
                    mp3_option = None
                    for sub in sub_items:
                        text = sub.text.lower()
                        if 'mp3' in text or 'audio' in text:
                            mp3_option = sub
                            break
                    
                    if mp3_option:
                        mp3_option.click()
                    
                    downloaded += 1
                    print(f"  [{i+1}/{len(more_buttons)}] ✅ Download iniciado")
                    time.sleep(2)
                else:
                    # Fecha o menu
                    driver.find_element(By.TAG_NAME, "body").click()
                    print(f"  [{i+1}/{len(more_buttons)}] ⚠️  Sem opção de download")
                    time.sleep(0.5)
                    
            except Exception as e:
                print(f"  [{i+1}/{len(more_buttons)}] ❌ {str(e)[:50]}")
                try:
                    driver.find_element(By.TAG_NAME, "body").click()
                except:
                    pass
                time.sleep(0.5)
        
        # Tenta ir para próxima página
        try:
            next_btn = driver.find_element(By.CSS_SELECTOR, 
                "button[aria-label='Next page'], [aria-label='Próxima página']")
            if next_btn.is_enabled():
                next_btn.click()
                page += 1
                time.sleep(2)
            else:
                break
        except:
            break
    
    return downloaded

def main():
    print("=" * 55)
    print("SUNO AUTO DOWNLOADER")
    print(f"Destino: {OUTPUT_DIR}")
    print("=" * 55)
    print("\n⚠️  O Chrome vai abrir automaticamente")
    print("   Não feche nem clique em nada durante o processo\n")
    
    driver = None
    try:
        driver = setup_driver()
        total = download_all_songs(driver)
        
        print(f"\n{'='*55}")
        print(f"✅ {total} downloads iniciados")
        print(f"📂 Aguardando downloads terminarem...")
        
        # Aguarda todos os downloads
        wait_for_download(OUTPUT_DIR, timeout=300)
        
        # Lista o que foi baixado
        files = glob.glob(os.path.join(OUTPUT_DIR, "*.mp3")) + \
                glob.glob(os.path.join(OUTPUT_DIR, "*.wav"))
        print(f"✅ {len(files)} arquivos em {OUTPUT_DIR}")
        print("=" * 55)
        
    except Exception as e:
        print(f"❌ Erro: {e}")
    finally:
        if driver:
            time.sleep(5)
            driver.quit()
    
    os.system('osascript -e \'display notification "Download Suno concluído!" with title "Suno" sound name "Glass"\'')

if __name__ == "__main__":
    main()
