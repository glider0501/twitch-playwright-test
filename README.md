# Twitch Playwright Tests Repository

**Playwright + pytest framework** for Twitch mobile testing

## Quick Start

### Clone & install

1. `git clone twitch-playwright-test`
2. `cd twitch-playwright-test`
3. `pip install -r requirements.txt`

### Tests execution command
* In order to execute tests run following command
    ```bash
    pytest --device="Pixel 5" --headed
    ```
* To generate html report from pytest execution use the command below
    ```bash
    pytest --device="Pixel 5" --html=report.html --self-contained-html
    ```

## Structure

```
twitch-playwright-test/
├── pages/           # Page Objects
│   ├── base_page.py
│   ├── twitch_home_page.py
│   ├── directory_page.py
│   └── streamer_page.py
├── utils/           # Helpers
│   └── page_utils.py
├── tests/           # Test cases
│   └── test_twitch_tour.py
├── conftest.py      # Fixtures
├── pytest.ini       # Config
└── requirements.txt
```

## Test Flow

1. **Navigate** Twitch (Pixel 5)
2. **Dismiss** consent banner  
3. **Search** "StarCraft II"
4. **Scroll** 2x (PageDown)
5. **Click** random streamer
6. **Screenshot** loaded stream

## Test execution example

![Pixel 5 Tests](artifacts/test_execution_01.gif)