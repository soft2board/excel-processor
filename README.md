# Excel/CSV Data Processor

A CLI tool for cleaning, merging, transforming, and reporting on Excel and CSV files. Powered by pandas.

## Features

- **Clean** — remove duplicates, fill missing values, strip whitespace, standardize dates
- **Merge** — combine multiple files (concat or join on columns)
- **Transform** — rename, drop columns, format dates, round numbers
- **Report** — generate summary reports with column stats
- **Configurable** — YAML configuration file
- **Multiple formats** — .xlsx, .xls, .csv input & output

## Quick Start

```bash
pip install -r requirements.txt
```

## Usage

### Clean a File

```bash
python main.py clean input/messy_data.xlsx --output output/cleaned_data.xlsx
```

### Merge Files

```bash
python main.py merge input/file1.xlsx input/file2.xlsx --output output/merged.xlsx
```

### Transform Data

```bash
python main.py transform input/data.xlsx --output output/transformed.xlsx
```

### Generate Report

```bash
python main.py report input/data.xlsx --title "Sales Data Summary"
```

### List Input Files

```bash
python main.py list --dir input
```

## Configuration

Edit `config.yaml` to customize behavior:

```yaml
clean:
  strip_whitespace: true
  remove_duplicates: true
  fill_na: ""
  drop_empty_rows: true
  standardize_dates: true

merge:
  join: outer
  on: null  # null = auto-detect common columns

transform:
  date_format: "%Y-%m-%d"
  numeric_decimal: 2
```

## Commands

| Command | Description |
|---------|-------------|
| `clean` | Clean data (dedupe, fill, strip) |
| `merge` | Combine multiple files |
| `transform` | Rename, drop, format columns |
| `report` | Generate summary report |
| `list` | Show files in input directory |

## Project Structure

```
excel-processor/
├── processor/
│   ├── cleaner.py         # Data cleaning
│   ├── merger.py          # File merging
│   ├── transformer.py     # Column transformation
│   └── reporter.py        # Summary reports
├── input/                 # Place input files here
├── output/                # Processed output
├── config.yaml
├── main.py
├── requirements.txt
└── README.md
```

## Use Cases

- Clean and standardize exported data
- Merge monthly reports into yearly summary
- Transform data format for import into another system
- Generate data quality reports
- Batch process hundreds of CSV files
