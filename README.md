# Sporty Group Test Automation Framework

Small Python test automation framework for the Sports Betting QA take-home assignment.

The framework is designed around two layers:

- `core`: reusable API and UI automation infrastructure.
- `tests`: pytest fixtures, schemas, and test cases.

Current implementation status:

- Framework bootstrap, shared config/logging, API infrastructure, API models/schemas, UI infrastructure, fixtures, and two automated test templates are implemented.
- Final local execution requires a real `SPORTY_USER_ID` and Chrome for the UI test.

## Application Under Test

- Base URL: `https://qae-assignment-tau.vercel.app`
- UI authorization: `?user-id=<user-id>`
- API authorization header: `x-user-id: <user-id>`
- API docs: `/api/docs`
- OpenAPI JSON: `/api/docs?format=json`

## Tech Stack

- Python 3.12
- Pytest
- AssertPy
- Selenium WebDriver
- Requests
- Pydantic v2
- Pydantic Settings
- JSON Schema
- Poetry
- Ruff

## Project Structure

```text
core/
  config.py
  logger.py
  api/
    clients/
      abstract_api_client.py
      betting_api_client.py
    models/
      base_response.py
      balance.py
      bet.py
      common.py
      match.py
  ui/
    browser/
      browser_factory.py
    elements/
      page_element.py
    pages/
      abstract_base_page.py
      stake_page.py

tests/
  api/
    conftest.py
    schema_loader.py
    schemas/
      place_bet_success_schema.json
      validation_error_schema.json
  ui/
    conftest.py
```

## Setup

Install Poetry if needed:

```powershell
py -m pip install pipx
py -m pipx ensurepath
pipx install poetry
```

Install dependencies:

```powershell
poetry install
```

Create local environment file:

```powershell
Copy-Item .env.example .env
```

Update `.env`:

```text
SPORTY_BASE_URL=https://qae-assignment-tau.vercel.app
SPORTY_USER_ID=<your-real-user-id>
SPORTY_BROWSER=chrome
SPORTY_HEADLESS=true
SPORTY_VERIFY_SSL=true
SPORTY_TIMEOUT_SECONDS=10
```

`SPORTY_USER_ID` is required. The framework fails fast if it is missing or left as `<your-user-id>`.

## Run Commands

Test execution:

```powershell
poetry run pytest tests/api -m api
poetry run pytest tests/ui -m ui
poetry run pytest -m smoke
poetry run pytest
```

Quality checks:

```powershell
poetry run ruff check core tests
poetry run ruff format core tests --check
```

## Configuration

Configuration is handled by `core.config.Settings` using `pydantic-settings`.

Supported variables:

- `SPORTY_BASE_URL`: application base URL.
- `SPORTY_USER_ID`: user context for UI and API authorization.
- `SPORTY_BROWSER`: currently `chrome`.
- `SPORTY_HEADLESS`: `true` or `false`.
- `SPORTY_VERIFY_SSL`: `true` by default. Set to `false` only for local certificate-chain issues.
- `SPORTY_TIMEOUT_SECONDS`: explicit wait and HTTP timeout.
- `SPORTY_LOG_LEVEL`: optional log level, defaults to `INFO`.

## API Layer

`AbstractAPIClient` owns the shared REST transport:

- `get`
- `post`
- `put`
- `patch`
- `delete`

It supports headers, query parameters, JSON body payloads, timeout handling, response wrapping, and request/response logging with masked sensitive values.

`BettingAPIClient` provides endpoint-specific methods:

- `get_matches()`
- `get_balance()`
- `place_bet(...)`
- `reset_balance()`

Responses are wrapped by `BaseAbstractResponse`. Contract parsing is handled by Pydantic models in `core/api/models`.

## UI Layer

The UI layer uses Selenium WebDriver with Page Object and Page Element patterns:

- `BrowserFactory`: Chrome WebDriver creation.
- `PageElement`: locator wrapper and basic element actions.
- `AbstractBasePage`: shared page navigation, waits, clicks, typing, screenshots.
- `StakePage`: single betting page object with stable app locators and business methods.

The page object uses stable IDs from the app bundle where available and XPath for structural locators such as match-card outcome selection.

## CI/CD Direction

CI should use direct Poetry commands:

```yaml
- run: poetry install
- run: poetry run pytest tests/api -m api
- run: poetry run pytest tests/ui -m ui
- run: poetry run ruff check core tests
```

For UI tests, CI should provide Chrome and run in headless mode.
