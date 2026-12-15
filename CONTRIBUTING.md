# Contributing to Sentence Filter

For bugs, include your operating system, Vesta and plugin versions, steps to reproduce, expected result and actual result. Remove API keys and private file paths. Use a short synthetic example.

For larger changes, open an issue first. Keep pull requests focused and add a regression test for behavior changes.

## Local development

Use Python 3.10+ in a virtual environment. From the repository root, run

```sh
python3 vesta_plugin.py validate .
python3 vesta_plugin.py test . --screen contains
python3 -m unittest
```

In Vesta, select **Plugins → Local Folder** and choose the checkout containing `vesta-plugin.json`. Use **Update** after editing files and repeat the [first run](README.md#first-run) before submitting.
