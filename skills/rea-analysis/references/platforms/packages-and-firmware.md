# Packages, scripts, bundled applications and firmware

- Inventory safely without executing contents. Identify container formats, manifest, entry points, embedded archives, dependencies and cross-language boundaries. Extract only to a separate authorized directory with safe path handling and bounded resource use; never trust archive paths, symlinks or automatic scripts.
- For scripts, use syntax-aware tools and source maps where present; distinguish generated/minified/obfuscated code from original source. Trace host/native interfaces and configuration. Do not run package install hooks to identify content.
- For firmware, establish architecture, memory map, partition/filesystem layout, endianness, compression and entry/boot metadata. Treat guessed load addresses as hypotheses. Do not flash hardware, execute unknown code, alter device state or bypass controls outside authorized scope.
- Mobile/desktop packages may contain managed, native and script components. Attribute findings to the correct member and hash. Use a format-aware backend where available; do not promise unpacking or analysis of every proprietary format.
