# Changelog

All notable changes to this fork are documented here. The format is loosely
based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).

## [Unreleased] — fork of MrSuicideParrot/Kaspersky-Password-Manager-to-CSV

### Fixed
- **Infinite loop on Windows CRLF input files.** `codecs.open()` does not perform universal-newlines translation, so readline returned `"Applications\r\n"` and the section-terminator comparisons never matched. Switched to the built-in `open()` in text mode, which normalizes `\r\n` → `\n`. Also resolves the `DeprecationWarning` emitted by `codecs.open()` on Python 3.12+.
- **Multi-line `Comment` and `Text` values were truncated.** The previous implementation stopped reading at the first blank line, so KPM comments split into paragraphs lost everything after the first paragraph. Reading now continues until the entry separator `---` (or EOF), preserving embedded blank lines and stripping only trailing blanks.
- **Unescaped CSV fields broke downstream parsers.** Values such as a Website URL like `site-a.com;site-b.com` injected an extra column. All fields are now RFC 4180 escaped: wrapped in `"..."` when they contain the delimiter, a double quote, or a newline, with internal quotes doubled as `""`.

### Changed
- **Unified 6-column output schema** for the default (non-NordPass) mode: `Website name;Website URL;Login name;Login;Password;Comment`. The leading `Websites`/`Applications`/`Note` section column was dropped. Applications leave the URL column empty; Notes pad the middle four columns with empty fields and put the note text in the Comment column.
- **Multi-line values are now joined with real newlines** inside the quoted CSV field (RFC 4180), so they render as proper multi-line cells in Excel, LibreOffice, Google Sheets, and most password managers. The previous implementation emitted the literal text ` \r ` between lines.

### Added
- **`-H` / `--with-headers` flag** to emit a header row as the first line of the CSV. Off by default. With `-n`, emits the NordPass 19-column header; without `-n`, emits `Website name;Website URL;Login name;Login;Password;Comment`.
- `.gitignore` covering Python bytecode, editor configs, generated CSV outputs, and personal exports (`p.txt`).

### Breaking changes
- NordPass mode (`-n`) no longer emits the NordPass header unconditionally. Pass `-n -H` to restore the previous behavior.
- Non-NordPass output rows no longer carry the leading `Websites`/`Applications`/`Note` label column; the schema is 6 columns instead of 7 (or 3 for Notes).
