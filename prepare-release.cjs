const fs = require("node:fs");
const { execFileSync } = require("node:child_process");

exports.prepare = (_, { nextRelease: { version } }) => {
  const path = "vesta-plugin.json";
  const manifest = fs.readFileSync(path, "utf8");
  const updated = manifest.replace(/"version": "[^"]+"/, '"version": "' + version + '"');
  if (JSON.parse(updated).version !== version) throw new Error("Missing manifest version");
  fs.writeFileSync(path, updated);
  execFileSync("python3", ["vesta_plugin.py", "validate", "."]);
  execFileSync("python3", ["-m", "zipfile", "-c", "sentence-filter-" + version + ".zip",
    path, "main.py", "vesta_plugin.py", "icon.png", "README.md", "LICENSE", "examples"]);
};
