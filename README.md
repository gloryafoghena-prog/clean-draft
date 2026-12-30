# clean-draft

FastAPI text cleaner and Manifest V3 Chrome/Edge extension that strips AI formatting artifacts (em dashes, stray backslashes, markdown symbols, curly quotes, hidden unicode) without changing your wording.

## Local web app

```bash
pip install -r requirements.txt
python main.py
```

Open `http://127.0.0.1:8103` in a browser.

## Browser extension

1. Open `chrome://extensions` or `edge://extensions`.
2. Turn on Developer mode.
3. Click Load unpacked and choose the `chrome_extension/` folder.

## Tests

```bash
python -m pytest -v
```

---

Afoghena Glory (`24AG034832`) · Financial Technology · CSC 331
