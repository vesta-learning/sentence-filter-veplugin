from unicodedata import normalize

from vesta_plugin import Checkbox, Column, Text, TextInput, VestaPlugin

plugin = VestaPlugin()


@plugin.on_render("main")
def instructions(_params):
    if plugin.locale.startswith("it"):
        return Text("Apri Flashcards in modalità esperto e attiva Sentence Filter nei filtri delle carte.")
    return Text("In Expert Mode, open Flashcards and enable Sentence Filter under Card Filters.")


@plugin.on_render("contains")
def controls(_params):
    it = plugin.locale.startswith("it")
    return Column([
        TextInput("term", label="Testo da cercare" if it else "Text to find",
                  placeholder="train"),
        Checkbox("exclude", "Escludi le corrispondenze" if it else "Exclude matches"),
        Checkbox("sensitive", "Distingui maiuscole e minuscole" if it else "Match case"),
        Text("Lascia vuoto per mantenere tutte le frasi." if it else "Leave blank to keep all sentences."),
    ])


@plugin.on_flashcards_filter("contains")
def contains(sentences, language, values):
    def canonical(text):
        text = normalize("NFC", " ".join(text.split()))
        return text if values.get("sensitive") else text.casefold()

    term = canonical(values.get("term") or "")
    exclude = bool(values.get("exclude"))
    return [not term or (term in canonical(row["text"])) != exclude for row in sentences]


if __name__ == "__main__":
    plugin.run()
