# Best One Line of Python

[![make.fun](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/DigitalDreams-Px/best-one-line-of-python/rank.svg)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/DigitalDreams-Px/best-one-line-of-python/reward.svg)](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875)

Entry for [Best One Line of Python](https://make.fun/c/u-mfnakmal-best-one-line-of-python-04eb5875) on make.fun.

## The one-liner

```python
__import__('http.server').server.ThreadingHTTPServer(('0.0.0.0', 8000), __import__('http.server').server.SimpleHTTPRequestHandler).serve_forever()
```

One line of Python, no imports, no framework, no config: run it and the
current directory is shared as a working web server on your network at
`http://localhost:8000` — a real job most people reach for a whole tool to do.

## How it works

`main.py` (Python standard library only, no network) writes the one-liner to
`/output/entry.txt`. Run it with:

```sh
python3 main.py
```
