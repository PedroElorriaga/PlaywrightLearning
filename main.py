from playwright.sync_api import sync_playwright


def run():
    with sync_playwright() as pw:
        # Configurações de inicialização
        chromium = pw.chromium
        browser = chromium.launch(
            headless=False,
            args=['--start-maximized'])
        context = browser.new_context(no_viewport=True)

        # Instancia de uma nova página
        page_1 = context.new_page()
        page_1.goto('https://playwright.dev/python/docs/api/class-playwright')

        page_1.title()  # Pega o titulo da página
        page_1.get_by_role("link", name="Docs").click()  # Botao Docs

        with context.expect_page() as page2_info:
            page_1.locator(
                '.navbar__item.navbar__link.header-github-link').click()

        page_2 = page2_info.value
        # Aguarda a página carregar completamente
        page_2.wait_for_load_state('domcontentloaded')

        search_button = page_2.get_by_role(
            "button", name="Search or jump to…")
        search_button.click()
        page_2.get_by_role("combobox", name="Search").press("ControlOrMeta+a")
        page_2.get_by_role("combobox", name="Search").fill('pedroelorriaga')
        page_2.get_by_role("combobox", name="Search").press("Enter")
        page_2.wait_for_timeout(3000)  # Pausa e execução por 3 Segundos

        page_1.bring_to_front()  # Volta para a primeira página
        page_1.wait_for_timeout(3000)

        browser.close()  # Fecha o browser


if __name__ == '__main__':
    run()
