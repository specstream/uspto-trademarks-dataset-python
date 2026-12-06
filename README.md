# US USPTO Trademarks Registry 2026 (Python CLI)

Zero dependency Python 3 standard library CLI to fetch, filter, and export the **US USPTO Trademarks Registry 2026** open dataset published by SpecStream on Hugging Face and Kaggle, or query the full live index via the SpecStream Search API.

## Open dataset links

- Hugging Face dataset: [SpecStreamAI/uspto-trademarks-2026](https://huggingface.co/datasets/SpecStreamAI/uspto-trademarks-2026)
- Kaggle dataset: [specstream/uspto-trademarks-2026](https://www.kaggle.com/datasets/specstream/uspto-trademarks-2026)
- Live SpecStream web catalog: [https://specstream.ai/data](https://specstream.ai/data)

## Quick start (stdlib Python 3, zero dependencies)

```bash
python3 cli.py --query "California" --limit 20
python3 cli.py --count-by State --limit 15
```

## Query the full live index via API

SpecStream indexes 86M+ live entity pages across 15 official registers, sells flat CSV lists from $15 to $99, caps weekly feeds at $199/mo, and provides a Search API ($1 per 1,000 calls) and MCP server at `https://api.specstream.ai/mcp`.

Get $2 of free API credit (no card required): [https://specstream.ai/signup?src=github](https://specstream.ai/signup?src=github)

```bash
export SPECSTREAM_API_KEY="your_key"
python3 cli.py --live-search "US USPTO Trademarks Registry 2026"
```

## License

MIT License (code). Dataset is licensed under CC BY 4.0.
