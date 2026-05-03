#!/usr/bin/env python3
"""
Baixa todas as músicas do Suno usando Playwright
Mais estável que Selenium no Mac
"""

import os, time, asyncio
from playwright.async_api import async_playwright

OUTPUT_DIR = os.path.expanduser("~/Music/Sound/Suno")
os.makedirs(OUTPUT_DIR, exist_ok=True)

SESSION_TOKEN = "eyJhbGciOiJSUzI1NiIsImtpZCI6InN1bm8tYXBpLXJzMjU2LWtleS0xIiwidHlwIjoiSldUIn0.eyJzdW5vLmNvbS9jbGFpbXMvdXNlcl9pZCI6Ijk5NmExZjE5LWVhNmMtNDZkNC1hZDM1LTEzNDU1ZDQxOTM2YyIsImh0dHBzOi8vc3Vuby5haS9jbGFpbXMvY2xlcmtfaWQiOiJ1c2VyXzJlTURReld6SVJiWDFWd1ViaUhsa1IwWlp0NyIsInN1bm8uY29tL2NsYWltcy90b2tlbl90eXBlIjoiYWNjZXNzIiwic3Vuby9kaWQiOjQ3NTAxNDMsImV4cCI6MTc3NzYyNDE4MywiYXVkIjoic3Vuby1hcGkiLCJzdWIiOiJ1c2VyXzJlTURReld6SVJiWDFWd1ViaUhsa1IwWlp0NyIsImF6cCI6Imh0dHBzOi8vc3Vuby5jb20iLCJmdmEiOlswLC0xXSwiaWF0IjoxNzc3NjIwNTgzLCJpc3MiOiJodHRwczovL2F1dGguc3Vuby5jb20iLCJqaXQiOiIwOWUzYmMyMy1iYTU2LTQwYmYtYWVmNy0wMzg1M2IwNmQ0ZDYiLCJwbGFuIjoiM2VhZWJlZjMtZWY0Ni00NDZhLTkzMWMtM2Q1MGNkMTUxNGYxOm1vbnRoOiIsInN1bm8vam9pbmVkIjoxNzExNzA1NTQzLCJzaWQiOiJzZXNzaW9uX2VjNGI0NmY4Y2Y0OTBiYzExYzk5NTciLCJzdW5vLmNvbS9jbGFpbXMvZW1haWwiOiJrY29zdGF0b0BnbWFpbC5jb20iLCJodHRwczovL3N1bm8uYWkvY2xhaW1zL2VtYWlsIjoia2Nvc3RhdG9AZ21haWwuY29tIiwic3Vuby9oYW5kbGUiOiJ0ZWNobmljYWxyZW5haXNzYW5jZTYxNSIsInN1bm8vdXNlcl9pZCI6Ijc4OTk2OTgiLCJzdW5vL3VzZXJuYW1lIjoia2Nvc3RhdG9AZ21haWwuY29tIn0.kpci6_aflcMKJYz51qi4i-kSMGm6VnMGGcvVgU50izAc1n8dpFdvzoT6iYVFSire6-pWfYkHYKG8gECihU839cjokDGj9Wh4lXYUOiGPTrAb9Rqkn-_PVHQWePx_prD3udLn2TFdzitz2cSIGF81FeqFDcZq147gau1kLDSurunR_GOxwdrCnHkgmIiXIn-tEG_uhWVfkNLlhqZ9ar-0ISd7rzQvI3qCdJD0IcDJtKZ18Hh8e5gjlOqQ7lA82jkIED7eMzKv8WmDjob3v2rtNjpPu0LJ7iwWQ3noDFlyJenjWCpoQhvLQSX5Z_TjPyF4MNnSR-SJkYEIooW4uT9PkQ"

async def main():
    print("=" * 50)
    print("SUNO DOWNLOADER — Playwright")
    print(f"Destino: {OUTPUT_DIR}")
    print("=" * 50)

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=False)
        context = await browser.new_context(
            accept_downloads=True,
        )

        # Injeta o cookie de sessão
        await context.add_cookies([
            {"name": "__session", "value": SESSION_TOKEN, "domain": "suno.com", "path": "/"},
            {"name": "__client", "value": SESSION_TOKEN, "domain": "auth.suno.com", "path": "/"},
        ])

        page = await context.new_page()
        page.set_default_timeout(30000)

        print("📡 Abrindo biblioteca do Suno...")
        await page.goto("https://suno.com/library")
        await page.wait_for_load_state("networkidle")
        await asyncio.sleep(3)

        # Verifica se está logado
        title = await page.title()
        print(f"Página: {title}")

        downloaded = 0
        page_num = 0

        while True:
            print(f"\n📄 Processando página {page_num + 1}...")

            # Pega todos os botões de 3 pontinhos
            more_btns = await page.query_selector_all("button[aria-label='More options'], button[data-context-menu-trigger='true']")

            if not more_btns:
                print("  Nenhuma música encontrada")
                break

            print(f"  {len(more_btns)} músicas")

            for i, btn in enumerate(more_btns):
                try:
                    await btn.scroll_into_view_if_needed()
                    await asyncio.sleep(0.3)
                    await btn.click()
                    await asyncio.sleep(0.8)

                    # Procura Download no menu
                    download_item = await page.query_selector("text=Download")
                    if not download_item:
                        download_item = await page.query_selector("[role='menuitem']:has-text('Download')")

                    if download_item:
                        await download_item.click()
                        await asyncio.sleep(0.5)

                        # Verifica submenu MP3
                        mp3_item = await page.query_selector("text=MP3")
                        if mp3_item:
                            async with page.expect_download() as dl_info:
                                await mp3_item.click()
                            download = await dl_info.value
                            dest = os.path.join(OUTPUT_DIR, download.suggested_filename)
                            await download.save_as(dest)
                            downloaded += 1
                            print(f"  [{i+1}/{len(more_btns)}] ✅ {download.suggested_filename}")
                        else:
                            # Tenta download direto
                            async with page.expect_download() as dl_info:
                                await download_item.click()
                            download = await dl_info.value
                            dest = os.path.join(OUTPUT_DIR, download.suggested_filename)
                            await download.save_as(dest)
                            downloaded += 1
                            print(f"  [{i+1}/{len(more_btns)}] ✅ {download.suggested_filename}")
                    else:
                        await page.keyboard.press("Escape")
                        print(f"  [{i+1}/{len(more_btns)}] ⚠️  Sem download")

                    await asyncio.sleep(0.5)

                except Exception as e:
                    print(f"  [{i+1}/{len(more_btns)}] ❌ {str(e)[:60]}")
                    await page.keyboard.press("Escape")
                    await asyncio.sleep(0.3)

            # Próxima página
            try:
                next_btn = await page.query_selector("button[aria-label='Next page']")
                if next_btn and await next_btn.is_enabled():
                    await next_btn.click()
                    page_num += 1
                    await asyncio.sleep(2)
                else:
                    break
            except:
                break

        print(f"\n{'='*50}")
        print(f"✅ {downloaded} músicas baixadas")
        print(f"📂 {OUTPUT_DIR}")
        print("=" * 50)

        await browser.close()

    os.system('osascript -e \'display notification "Download Suno concluído!" with title "Suno" sound name "Glass"\'')

asyncio.run(main())
