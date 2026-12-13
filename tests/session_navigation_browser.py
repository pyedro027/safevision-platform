"""Session cleanup and keyboard navigation on isolated loopback data."""
import os

from playwright.sync_api import expect, sync_playwright

import platform_fixture as api


def run(browser):
    context = browser.new_context()
    errors = []
    context.on('weberror', lambda e: errors.append(str(e.error)))
    context.route('**/*', lambda route: route.continue_()
                  if route.request.url.startswith(api.origin + '/') else route.abort())
    for pattern in ("/config.json", "/auth/v1/**", "/rest/v1/**"):
        context.route(api.origin + pattern, api.simulated_api)

    tab = context.new_page()

    def button(label):
        return tab.get_by_role('button', name=label, exact=True)

    def login(password):
        tab.get_by_label('E-mail', exact=True).fill(api.user['email'])
        tab.locator('#auth-password').fill(password)
        button('Entrar').click()

    tab.goto(api.origin + '/#conta')
    button('Mostrar').click()
    login('invalid-fixture')
    expect(tab.locator('#feedback')).to_contain_text('E-mail ou senha incorretos')
    expect(tab.locator('#auth-password')).to_have_value('')
    expect(tab.locator('#auth-password')).to_have_attribute('type', 'password')
    expect(button('Mostrar')).to_have_attribute('aria-pressed', 'false')
    login('test-password-123')
    expect(tab.locator('#account-link')).to_have_text(api.user['email'])
    tab.get_by_role('link', name='Meus projetos', exact=True).click()
    button('Novo projeto').click()
    tab.get_by_label('Nome do projeto').fill('Projeto de ensaio privado')
    button('Criar projeto').click()
    tab.get_by_role('link', name='Projeto de ensaio privado').click()
    expect(tab.locator('#project-history')).to_contain_text('Projeto de ensaio privado')
    detail = tab.url
    tab.locator('.skip').focus()
    tab.keyboard.press('Enter')
    expect(tab.locator('#conteudo')).to_be_focused()
    expect(tab).to_have_url(detail)
    other = context.new_page()
    other.goto(api.origin + '/#conta')
    other.get_by_role('button', name='Sair', exact=True).click()
    expect(other.locator('#account-link')).to_have_text('Entrar')
    expect(tab.locator('#account-link')).to_have_text('Entrar')
    expect(tab.locator('body')).not_to_contain_text('Projeto de ensaio privado')
    expect(tab.get_by_text('Entre na sua conta')).to_be_visible()
    direct = context.new_page()
    direct.goto(api.origin + '/#conteudo')
    expect(direct.get_by_role('heading', name='Visão geral')).to_be_visible()
    expect(direct).to_have_url(api.origin + '/#inicio')
    assert not errors, errors
    context.close()


if __name__ == '__main__':
    api.start()
    try:
        with sync_playwright() as p:
            options = {'executable_path': os.environ['CHROME_PATH']} if os.getenv('CHROME_PATH') else {'channel': 'chrome'}
            browser = p.chromium.launch(**options)
            run(browser)
            browser.close()
        print('OK · senha, salto para o conteúdo, saída em outra aba e acesso direto')
    finally:
        api.server.shutdown()
