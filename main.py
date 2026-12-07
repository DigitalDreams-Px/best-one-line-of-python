#!/usr/bin/env python3
"""Write the Best One Line of Python entry to /output/entry.txt.

The entry is a single line of Python: a complete, working web server.
Run it and the current directory is shared on your network at
http://localhost:8000 -- no framework, no config, no second line.
"""

import os

ONE_LINER = (
    "__import__('http.server').server.ThreadingHTTPServer(('0.0.0.0', 8000), "
    "__import__('http.server').server.SimpleHTTPRequestHandler).serve_forever()"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ONE_LINER)


if __name__ == "__main__":
    main()
