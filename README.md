# 💸 LLM Cost Calculator

[![CI](https://github.com/Neaterry6/llm-cost-calculator/actions/workflows/ci.yml/badge.svg)](https://github.com/Neaterry6/llm-cost-calculator/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![Dependencies](https://img.shields.io/badge/dependencies-none-brightgreen)
![License](https://img.shields.io/badge/license-MIT-green)

Estimate tokens and calculate LLM API costs — editable pricing table, batch and monthly projections.

Part of the AI & web developer toolkit by [Neaterry6](https://github.com/Neaterry6): [prompt-tester-cli](https://github.com/Neaterry6/prompt-tester-cli) · [llm-cost-calculator](https://github.com/Neaterry6/llm-cost-calculator) · [dataset-cleaner-cli](https://github.com/Neaterry6/dataset-cleaner-cli) · [rag-chunker-toolkit](https://github.com/Neaterry6/rag-chunker-toolkit) · [webhook-tester-cli](https://github.com/Neaterry6/webhook-tester-cli) · [mock-api-server](https://github.com/Neaterry6/mock-api-server) · [env-manager-cli](https://github.com/Neaterry6/env-manager-cli)

## ✨ Features

- **Token estimation** for text/files (heuristic, no tokenizer dependency)
- **Editable pricing** — built-in table you can override with `--pricing pricing.json`
- **Batch mode**: cost a JSONL file of requests before you run it
- **Monthly projection** from daily request volume

## 📦 Install

Requires Python 3.10+. No third-party dependencies.

```bash
pip install git+https://github.com/Neaterry6/llm-cost-calculator
```

Or from source:

```bash
git clone https://github.com/Neaterry6/llm-cost-calculator
cd llm-cost-calculator
pip install -e .
```

## 🚀 Usage

```bash
llm-cost models
llm-cost estimate prompt.txt
llm-cost calc --model gpt-4o-mini --input-tokens 1200 --output-tokens 400 --requests-per-day 5000
llm-cost batch requests.jsonl --model gpt-4o-mini
```

Run `llm-cost --help` for every option. See [`examples/`](examples/) for sample inputs.

## ⚖️ Responsible use

Only use this tool on systems, data and accounts you own or have explicit permission to work with. See [SECURITY.md](SECURITY.md).

## 🛠️ Development

```bash
python -m unittest discover -s tests -v
```

## 📄 License

MIT © Akewushola Abdulbakri Temitope ([Neaterry6](https://github.com/Neaterry6)) — see [LICENSE](LICENSE).
