# 🎭 Playwright Python Portfolio

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Playwright](https://img.shields.io/badge/Playwright-2EAD33?style=for-the-badge&logo=playwright&logoColor=white)
![pytest](https://img.shields.io/badge/pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)
![GitHub](https://img.shields.io/badge/GitHub-181717?style=for-the-badge&logo=github&logoColor=white)

Testes automatizados end-to-end (E2E) com **Playwright** e **Python**, executados com **pytest**. Os testes de login e inventário usam o site de práticas [Sauce Demo](https://www.saucedemo.com/), e o primeiro teste usa o site oficial do [Playwright](https://playwright.dev/).

## 🛠️ Tecnologias

- Python
- Playwright (`playwright.sync_api`)
- pytest (via `pytest-playwright`)

## 📁 Estrutura do projeto

```
tests/
├── conftest.py         # Login reutilizável via storage state
├── test_primero.py     # Verifica o título do site oficial do Playwright
├── test_login.py       # Login com sucesso, usando contexto limpo (sem sessão salva)
└── test_inventario.py  # Valida que o inventário exibe 6 produtos
```

## 🔐 Como funciona o login reutilizável

O arquivo `conftest.py` faz o login **uma única vez por sessão do pytest** e salva o estado (cookies e storage) em `.auth/state.json`. Depois, cada teste recebe um contexto de navegador já autenticado.

1. A fixture `login_state` (`scope="session"`, `autouse=True`) abre o Sauce Demo, preenche usuário e senha, clica em login e espera chegar em `/inventory.html`.
2. O estado da sessão é salvo em `.auth/state.json`.
3. A fixture `browser_context_args` injeta esse arquivo em todos os contextos dos testes.

Observação: o que é salvo é a sessão (cookies/storage), não a página. Por isso, cada teste precisa navegar até a página desejada com `page.goto(...)`.

O `test_login.py` usa um contexto limpo, sem a sessão salva, para testar o fluxo de login em si.

## ▶️ Como executar

1. Clone o repositório:

   ```bash
   git clone https://github.com/rodrigomoraazocar/playwright-python-portfolio.git
   cd playwright-python-portfolio
   ```

2. Instale as dependências e os navegadores:

   ```bash
   pip install pytest-playwright
   playwright install
   ```

3. Execute os testes a partir da raiz do projeto:

   ```bash
   pytest
   ```

   Para ver o navegador durante a execução:

   ```bash
   pytest --headed
   ```

## 🧪 Exemplo de teste

```python
from playwright.sync_api import Page, expect


def test_inventario(page: Page):
    page.goto("https://www.saucedemo.com/inventory.html")

    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    expect(page.locator(".inventory_item")).to_have_count(6)
```

## 🚀 Próximos passos

- Adicionar produto ao carrinho
- Ordenar produtos no inventário
- Fluxo de checkout

## 👤 Autor

Rodrigo Mora — [GitHub](https://github.com/rodrigomoraazocar)
