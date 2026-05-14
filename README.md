# Kaspersky Password Manager to CSV

> Fork of [MrSuicideParrot/Kaspersky-Password-Manager-to-CSV](https://github.com/MrSuicideParrot/Kaspersky-Password-Manager-to-CSV)
> with fixes for Windows CRLF input, multi-line comments, RFC 4180 CSV
> escaping, and an optional header row. See [CHANGELOG.md](CHANGELOG.md)
> for the full list of changes.

When you want to give up on Kaspersky Password Manager, you have a problem. You can export your passwords, but they are not in a standard format. This program is your solution: a converter from the Kaspersky Password Manager export format to a CSV.

## Features

* Converts the **Websites**, **Applications** and **Notes** sections from a KPM export.
* Multi-line `Comment` / `Text` values are preserved as proper multi-line CSV fields (RFC 4180).
* All fields are CSV-escaped: any value containing the delimiter (`;`), a double quote, or a newline is wrapped in `"..."` and internal quotes are doubled.
* Unified 6-column output schema (Website name; Website URL; Login name; Login; Password; Comment) — Applications and Notes are padded with empty columns so everything lives in one importable table.
* Optional header row (`-H`).
* NordPass-compatible CSV format (`-n`), originally contributed by @Xzenx86.

## How to use it
```
$ python3 KPM_to_CSV.py --help
usage: KPM_to_CSV.py [-h] [-i INPUT_FILE] [-o OUTPUT_FILE] [-n] [-H]

Kaspersky Password Manager conveter to CSV

optional arguments:
  -h, --help            show this help message and exit
  -i INPUT_FILE, --input_file INPUT_FILE
                        Kaspersky Password Manager export file
  -o OUTPUT_FILE, --output_file OUTPUT_FILE
                        Custom CSV file name
  -n, --nordpass        Convert to NordPass CSV
  -H, --with-headers    Write a header row as the first line of the CSV
```

### Examples

```bash
# Basic conversion (no header row)
python3 KPM_to_CSV.py -i export.txt -o passwords.csv

# With a header row
python3 KPM_to_CSV.py -i export.txt -o passwords.csv -H

# NordPass-compatible export (with the NordPass header)
python3 KPM_to_CSV.py -i export.txt -o passwords.csv -n -H
```
