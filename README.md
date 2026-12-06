# cronlens

Offline explainer for classic five-field cron expressions. Supports lists, ranges, wildcards and steps, and prints upcoming local wall-clock times.

![Python](https://img.shields.io/badge/Python-3.9%2B-blue) ![MIT](https://img.shields.io/badge/license-MIT-green)

![Clock](assets/clock.svg)

## Usage
```bash
python3 main.py "*/15 9-17 * * 1-5"
python3 main.py "0 9 * * 1" -n 8
python3 main.py --self-test
```
No seconds, nicknames, timezone prefixes or vendor-specific day-field semantics. Uses local timezone and searches at most one year.

## Contributing
Add tests and document dialect-specific behavior for syntax extensions.

## License
MIT — see [LICENSE](LICENSE).
