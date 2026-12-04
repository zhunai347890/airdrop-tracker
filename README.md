# airdrop-tracker

**Personal research journal for public onchain campaign data.**

![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg) ![Python](https://img.shields.io/badge/Python-3.10%2B-blue.svg) ![Status](https://img.shields.io/badge/Status-active-green.svg)

> ⚠️ **Safety first / 安全声明**
> Testnet, owned funds or explicitly authorized environments only. Never commit private keys, mnemonics or API keys.
> 仅限测试网、自有资金或获授权环境。绝不提交私钥、助记词或 API Key。不用于攻击、盗取或规避监管。


## Overview
A local-first, read-only research journal for **public onchain programs**: record published snapshot dates, public criteria and your own notes, then export a CSV report. No wallet connection, no private keys, no token claims and no interaction automation.

## Features
- `AirdropRecord` model with project, chain, snapshot, criteria and status.
- CSV and JSON export for personal bookkeeping.
- Summary by chain and by status.
- Plain-text storage: you own the data and can audit it.

## Quick start
```bash
git clone https://github.com/zhunai347890/airdrop-tracker.git
cd airdrop-tracker
python src/airdrop_tracker.py --demo
```

## Data fields
| Field | Meaning |
| --- | --- |
| `project` | Campaign name |
| `chain` | Chain identifier |
| `snapshot` | Snapshot date (ISO 8601) |
| `criteria` | Eligibility notes |
| `status` | `watching` / `eligible` / `reviewed` |

## Safety
Track public information only. Do not store seed phrases, exchange credentials or KYC documents here.


## Roadmap
- [ ] Core framework and documentation
- [ ] Community feedback and issue-driven improvements
- [ ] Optional provider adapters (testnet first)

## Contributing
Issues and pull requests are welcome. Keep changes small, documented and testnet-safe.
Read [SECURITY.md](SECURITY.md) before opening a PR.

## License
[MIT](LICENSE) © 2026 Zhunai · Onchain Labs
