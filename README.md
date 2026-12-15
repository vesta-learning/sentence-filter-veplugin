# Sentence Filter for Vesta

[![GitHub Sponsors](https://img.shields.io/badge/Sponsor-%E2%9D%A4-ea4aaa?logo=github&style=flat)](https://github.com/sponsors/pierspad) [![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20A%20Coffee-Donate-yellow?logo=buymeacoffee)](https://buymeacoffee.com/pierspad) [![Ko-fi](https://img.shields.io/badge/Ko--fi-Support-ff5e5b?logo=ko-fi)](https://ko-fi.com/pierspad)

Keep or exclude subtitle sentences by literal text before exporting flashcards in [Vesta](https://github.com/vesta-learning/vesta). Matches include parts of words. Spaces and line breaks are treated alike. No Anki connection, downloads or external Python packages are needed for filtering.

## Install

Use Python 3.10+ and a Vesta build with `flashcards.filter` support (Vesta 1.4.0 and 1.5.0-dev.3 lack this feature). Under **Plugins → Repository URL**, paste `https://github.com/vesta-learning/sentence-filter-veplugin`. Install, review the permission to read candidate sentences and enable the plugin.

## Try it

In Expert Mode, load [demo.srt](examples/demo.srt) in Flashcards. Under **Card Filters**, turn on **Sentence Filter · Text match** with other filters off. Enter `train` and refresh the preview. Expect sentences 1 and 3. **Match case** leaves only 1. Switch it off and select **Exclude matches** to keep 2 and 4. Clearing the field keeps all four.

## Development

Run `python3 -m unittest` and `python3 vesta_plugin.py test . --screen contains` from the plugin directory.

## License and AI disclosure

GPL-3.0-only. Includes the [Vesta Python SDK](https://github.com/vesta-learning/vesta/tree/dev/docs/plugin-sdk) by pierspad and contributors. OpenAI Codex generated the plugin implementation, tests and documentation.
