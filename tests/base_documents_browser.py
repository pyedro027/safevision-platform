"""Verify the document-enabled rehearsal build without contacting account services."""
import hashlib
import json
import os

from playwright.sync_api import expect, sync_playwright
from quest_browser import ROOT, start_server


def main():
    server, origin = start_server(ROOT / "dist")
    try:
        with sync_playwright() as playwright:
            browser = playwright.chromium.launch(executable_path=os.environ["CHROME_PATH"])
            page = browser.new_page()
            page.goto(origin + "/#aurea")
            page.get_by_role("button", name="Arquivos-base", exact=True).click()
            expect(page.locator("#clinic-documents-title")).to_be_focused()
            files = page.locator(".clinic-document")
            expect(files).to_have_count(2)
            hashes = {}
            for index in range(2):
                row = files.nth(index)
                row.locator("summary").click()
                link = row.get_by_role("link", name="Baixar PDF")
                with page.expect_download() as pending:
                    link.click()
                download = pending.value
                hashes[download.suggested_filename] = hashlib.sha256(download.path().read_bytes()).hexdigest()
                row.get_by_role("button", name="Visualizar").click()
                expect(row.locator("iframe")).to_have_count(1)
            assert hashes == {
                "SAFEVISION_V03_PLANTAS_2D.pdf": "68b62a86febada08ce1bf62545437b521abe642a551f0a641aa172b047cbbd9f",
                "SAFEVISION_V03_DETALHE_TECNICO_R03.pdf": "2f6541770428731310ae5089034c5f76e063a8ba9fedf005ea024dfa4a55e316",
            }
            page.get_by_role("link", name="Abrir o modelo correspondente").click()
            expect(page.locator(".viewer-shell")).to_be_visible()
            page.get_by_role("button", name="Voltar à clínica").click()
            expect(page.locator("#clinic-documents")).to_be_visible()
            page.goto(origin + "/#studio")
            page.get_by_role("button", name="Utilizar arquivos demonstrativos").click()
            expect(page.get_by_role("button", name="Preparar demonstração")).to_be_enabled()
            expect(page.locator(".studio-files li")).to_have_count(2)
            print(json.dumps({"downloads_sha256": hashes, "modelo_e_retorno": True, "studio_sem_upload": True}))
            browser.close()
    finally:
        server.shutdown()
        server.server_close()


if __name__ == "__main__":
    main()
