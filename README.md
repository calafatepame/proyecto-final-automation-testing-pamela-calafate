# Proyecto final: Automatización de pruebas (UI + API)

## Propósito del proyecto

Framework de pruebas automatizadas en Python que cubre dos capas:

- **UI** con Selenium WebDriver sobre [saucedemo.com](https://www.saucedemo.com), un sitio demo para practicar testing:
  login (exitoso e inválido), catálogo, carrito y compra completa (checkout), incluyendo escenarios negativos.
- **API** con `requests` sobre [JSONPlaceholder](https://jsonplaceholder.typicode.com): peticiones GET, POST y DELETE,
  un caso de error (404) y un flujo encadenado.

Las pruebas se ejecutan de forma automática en GitHub Actions con cada `push`.

## Tecnologías utilizadas

- Python 3
- Selenium WebDriver (pruebas de UI)
- Requests (pruebas de API)
- Pytest y pytest-html (ejecución y reporte HTML)
- GitHub Actions (integración continua)
- Git y GitHub

## Estructura del proyecto

```
├── .github/workflows/tests.yml   # Pipeline de GitHub Actions
├── api/
│   ├── metodos_http.py           # Funciones que hacen las peticiones (GET, POST, DELETE)
│   └── validaciones.py           # Helper para validar el código de estado
├── data/
│   ├── login.json                # Datos de prueba de login (válidos e inválidos)
│   └── checkout.json             # Datos de prueba del checkout (completos e incompletos)
├── pages/                        # Page Object Model: una clase por página
│   ├── base_page.py              # Esperas y acciones comunes
│   ├── login_page.py
│   ├── inventory_page.py
│   ├── cart_page.py
│   └── checkout_page.py
├── tests/
│   ├── ui/                       # test_login, test_inventario, test_carrito, test_checkout
│   └── api/                      # test_api
├── utils/datos.py                # Lectura de los JSON y parametrización
├── conftest.py                   # Navegador, capturas de pantalla y reporte HTML
├── pytest.ini                    # Configuración de pytest, reporte y log
├── requirements.txt              # Dependencias
└── README.md
```

## Cómo instalar las dependencias

Necesitás Python 3 y Google Chrome instalados.

```bash
python3 -m venv venv
source venv/bin/activate        # En Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## Cómo ejecutar las pruebas

```bash
pytest -v                       # todas las pruebas (UI + API)
pytest tests/ui -v              # solo UI
pytest tests/api -v             # solo API
```

Para que Chrome no abra ventana (como en GitHub Actions) se define la variable `HEADLESS=1`:

```bash
HEADLESS=1 pytest -v            # En Windows (PowerShell): $env:HEADLESS=1; pytest -v
```

Al terminar se genera el reporte automáticamente: no hace falta pasar `--html`, ya está configurado en `pytest.ini`.

## Cómo interpretar los reportes generados

Todo se guarda en la carpeta `reports/`:

- **`reporte.html`**: reporte de la ejecución. Abrilo con el navegador. Muestra el resumen (cuántos tests
  pasaron, fallaron o dieron error), y una tabla con cada test, su resultado (`Passed` / `Failed`) y su duración.
  Al hacer clic en una fila fallida se despliega el detalle del error y la **captura de pantalla** del momento de la falla
  (solo en las pruebas de UI).
- **`ejecucion.log`**: registro paso a paso (abrir navegador, login, peticiones HTTP, validaciones, resultado de cada test).
  Sirve para depurar: al buscar un test que falló se ve qué hizo justo antes.
- **`fallo_<test>_<fecha>_<hora>.png`**: la captura de pantalla de cada test de UI que falla, con el nombre del test y la
  fecha y hora (`AAAAMMDD_HHMMSS`).

En **GitHub Actions**, entrá a la pestaña *Actions*, abrí la ejecución y al final de la página, en *Artifacts*, descargá
`reportes` (un `.zip` con los tres archivos anteriores).

## Decisiones de diseño

- **Page Object Model:** cada página tiene su clase con los localizadores y las acciones; los tests solo describen
  el flujo y validan, sin tocar Selenium directamente.
- **Datos externos y parametrización:** los datos de login y checkout están en `data/*.json` y se usan con
  `@pytest.mark.parametrize`; para sumar un caso nuevo se agrega un bloque al JSON, sin tocar el código.
- **Tests independientes:** cada test abre su propio navegador (fixture `driver`), así que la falla de uno no afecta a los demás.
- **Esperas explícitas** (`WebDriverWait`) en lugar de pausas fijas.
- **Capturas automáticas:** un hook de pytest en `conftest.py` saca la captura cuando falla un test de UI, la guarda con
  nombre y fecha/hora, y la incrusta en el reporte HTML.
- **API separada de las validaciones:** `api/metodos_http.py` hace las peticiones y los tests validan estructura y contenido.
