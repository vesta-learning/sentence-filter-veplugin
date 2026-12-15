<!-- SPDX-License-Identifier: GPL-3.0-only -->
# <img src="icon.png" alt="" height="42" align="absmiddle"> Sentence Filter

[![CI](https://github.com/vesta-learning/sentence-filter-veplugin/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/vesta-learning/sentence-filter-veplugin/actions/workflows/ci.yml) [![Release](https://img.shields.io/github/v/release/vesta-learning/sentence-filter-veplugin?sort=semver)](https://github.com/vesta-learning/sentence-filter-veplugin/releases/latest) [![Vesta](https://img.shields.io/badge/Vesta-1.5.0%2B-7357db)](https://github.com/vesta-learning/vesta/releases/tag/v1.5.0) [![Python](https://img.shields.io/badge/Python-3.10%2B-3776ab)](https://www.python.org/downloads/) [![License](https://img.shields.io/badge/License-GPL--3.0--only-blue)](LICENSE)

[![GitHub Sponsors](https://img.shields.io/badge/Sponsor-%E2%9D%A4-ea4aaa?logo=github&style=flat)](https://github.com/sponsors/pierspad) [![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20A%20Coffee-Donate-yellow?logo=buymeacoffee)](https://buymeacoffee.com/pierspad) [![Ko-fi](https://img.shields.io/badge/Ko--fi-Support-ff5e5b?logo=ko-fi)](https://ko-fi.com/pierspad)

Keep or exclude subtitle sentences that contain a word or phrase before making flashcards in [Vesta](https://github.com/vesta-learning/vesta). Text matching runs locally without Anki.

## Install

Use [Vesta 1.5.0](https://github.com/vesta-learning/vesta/releases/tag/v1.5.0) or newer and Python 3.10+. In **Plugins → Repository URL**, paste

```text
https://github.com/vesta-learning/sentence-filter-veplugin
```

Choose **Install Plugin**, review the request for access to candidate sentences and enable the plugin.

## First run

1. Turn on **Expert Mode**. In **Flashcards**, load [demo.srt](examples/demo.srt) with other filters off.
2. Open **Card Filters**, enable **Sentence Filter · Text match** and enter `train`.
3. Refresh the preview. Lines **1 and 3** should be active. **Match case** leaves only line **1**. Turn it off and select **Exclude matches** to keep **2 and 4**.

Clear the field to keep all four. Matching includes parts of words and treats line breaks like spaces.

## Contributing

[Report a bug](https://github.com/vesta-learning/sentence-filter-veplugin/issues/new) or send a pull request. See [CONTRIBUTING.md](CONTRIBUTING.md) for local setup and tests.

## LLM Disclosure

OpenAI Codex generated the filter implementation, icon, tests and documentation. Filtering uses literal text comparisons and runs without a language model.

## License

Licensed under the [GNU General Public License v3 only](LICENSE). Includes the [Vesta Python SDK](https://github.com/vesta-learning/vesta/tree/v1.5.0/docs/plugin-sdk) by pierspad and contributors.
