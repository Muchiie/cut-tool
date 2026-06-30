# cut — Unix Tool in Python

A Python implementation of the classic Unix `cut` command-line tool, built as part of the [Coding Challenges](https://codingchallenges.fyi/challenges/challenge-cut) series.

`cut` extracts selected fields/columns from each line of a file or input stream, following the Unix philosophy of doing one thing well and composing cleanly with other tools.

---

## Features

- Extract one or more fields from delimited text files
- Configurable delimiter (default: tab)
- Supports comma-separated or space-separated field lists (`-f1,2` or `-f "1 2"`)
- Reads from files or standard input (stdin)
- Pipeable with other command-line tools

---

## Requirements

- Python 3.x

No external libraries required — uses only the Python standard library.

---

## Usage

```
python cut.py -f LIST [-d DELIM] [FILE]
```

| Argument | Description |
|----------|-------------|
| `-f LIST` | Fields to extract (required). E.g. `-f2`, `-f1,2`, `-f "1 2"` |
| `-d DELIM` | Field delimiter (default: tab) |
| `FILE` | File to read from. Omit or use `-` for stdin |

---

## Examples

### Extract a single field (tab-separated)
```bash
python cut.py -f2 sample.tsv
```
```
f1
1
6
11
16
21
```

### Extract a field with a custom delimiter
```bash
python cut.py -f1 "-d," fourchords.csv
```
```
Song title
"10000 Reasons (Bless the Lord)"
"20 Good Reasons"
...
```

### Extract multiple fields
```bash
python cut.py "-f1,2" sample.tsv
```
```
f0      f1
0       1
5       6
10      11
```

### Read from stdin (pipe)
```bash
# Unix/macOS/Linux
tail -n5 fourchords.csv | python cut.py "-d," -f "1 2"

# Windows PowerShell
Get-Content fourchords.csv | Select-Object -Last 5 | python cut.py "-d," -f "1 2"
```
```
"Young Volcanoes",Fall Out Boy
"You Found Me",The Fray
"You'll Think Of Me",Keith Urban
"You're Not Sorry",Taylor Swift
"Zombie",The Cranberries
```

### Pipeline — count unique artists
```bash
# Unix/macOS/Linux
cut -f2 -d, fourchords.csv | uniq | wc -l

# Windows PowerShell
python cut.py -f2 "-d," fourchords.csv | Sort-Object -Unique | Measure-Object -Line
```

---

## Windows PowerShell Notes

PowerShell treats commas as list separators, so wrap delimiter arguments in quotes:

```powershell
# Correct
python cut.py "-f1,2" sample.tsv
python cut.py -f1 "-d," fourchords.csv

# Incorrect (PowerShell will misparse the comma)
python cut.py -f1,2 sample.tsv
python cut.py -f1 -d, fourchords.csv
```

---

## Project Structure

```
.
├── cut.py          # Main tool
├── sample.tsv      # Tab-separated test data
├── fourchords.csv  # Comma-separated test data
└── README.md
```

---

## How It Works

1. **Argument parsing** — uses Python's `argparse` to handle `-f`, `-d`, and file arguments
2. **Field parsing** — converts the field list (e.g. `"1,2"` or `"1 2"`) into 0-based indices
3. **Line processing** — splits each line by the delimiter, selects the requested fields, and rejoins them
4. **Stdin support** — if no file is given or `-` is passed, reads from `sys.stdin`
5. **Error handling** — missing files, bad field numbers, and broken pipes are all handled gracefully

---

## Steps Completed

| Step | Feature |
|------|---------|
| 1 | Extract a single field from a tab-separated file |
| 2 | Custom delimiter with `-d` flag |
| 3 | Multiple fields with `-f1,2` or `-f "1 2"` |
| 4 | Read from stdin via pipes |
| 5 | Compose with other tools in a data pipeline |

---

## License

MIT
