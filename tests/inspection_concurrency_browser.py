"""Regressions for local inspection drafts and print. Uses only a fresh loopback context."""
from playwright.sync_api import expect
from edition_fixture import session

with session("inspection_concurrency") as (page, origin, shot, result):
    def open_form(tab, code="R01"):
        tab.goto(origin + "/#inspecoes/" + code)
        expect(tab.locator("#evaluation")).to_be_visible()
        return tab.locator("#inspection-notes")

    def save(tab):
        tab.locator("#evaluation button").click()

    notes = open_form(page)
    with page.expect_popup() as opened:
        page.evaluate("() => { window.open('about:blank'); }")
    other = opened.value
    other.route("**/*", lambda route: route.fulfill(json={}) if route.request.url == origin + "/config.json"
                else route.continue_() if route.request.url.startswith(origin + "/") else route.abort())
    expect(page.locator("#draft-origin")).to_have_text("Sem registro")
    result["empty_status"] = True
    original = "\nObservação em duas linhas\nClínica ÁUREA"
    notes.fill(original)
    page.locator("#inspection-advice").fill("\nRevisar")
    save(page)
    expect(page.locator("#save-message")).to_contain_text("salvo")
    page.reload()
    expect(notes).to_have_value(original)
    expect(page.locator("#inspection-advice")).to_have_value("\nRevisar")
    result["leading_blank_line"] = True

    other_notes = open_form(other)
    other_notes.fill("Nova versão em outra aba")
    save(other)
    notes.fill("Texto que deve continuar disponível")
    save(page)
    expect(page.locator("#save-message")).to_contain_text("mudou")
    expect(notes).to_have_value("Texto que deve continuar disponível")
    other.reload()
    expect(other_notes).to_have_value("Nova versão em outra aba")
    result["stale_save"] = True

    page.once("dialog", lambda dialog: dialog.accept())
    page.locator("[data-clear]").click()
    expect(notes).to_have_value("Texto que deve continuar disponível")
    other.reload()
    expect(other_notes).to_have_value("Nova versão em outra aba")
    result["stale_clear"] = True

    page.on("dialog", lambda dialog: dialog.accept())
    page.reload()
    expect(notes).to_have_value("Nova versão em outra aba")
    notes.fill("Edição consciente")
    save(page)
    expect(page.locator("#save-message")).to_contain_text("salvo")
    other.reload()
    expect(other_notes).to_have_value("Edição consciente")
    other.close()

    page.add_init_script("""Object.defineProperty(window, 'localStorage', {
      get() { throw new DOMException('Storage denied', 'SecurityError'); }
    });""")
    page.goto(origin + "/#relatorios")
    page.reload()
    expect(page.locator('[role="alert"]')).to_contain_text("armazenamento")
    expect(page.locator("[data-clear]")).to_have_count(0)
    page.goto(origin + "/#inspecoes/R01")
    expect(page.locator('[role="alert"]')).to_contain_text("armazenamento")
    page.goto(origin + "/#inicio")
    expect(page.get_by_role("heading", name="Visão geral")).to_be_visible()
    result["storage_denied"] = True
