# YAML to Tree Diagram Converter

A Python script that converts hierarchical YAML data into visual tree diagram images.

## Requirements

- Python 3.x
- Graphviz (system package)

## Installation

1. Install system dependency (Graphviz):
   ```bash
   # On Ubuntu/Debian
   sudo apt-get install graphviz
   
   # On macOS
   brew install graphviz
   
   # On Windows
   # Download from: https://graphviz.org/download/
   ```

2. Install Python packages (already installed in virtual environment):
   ```bash
   pip install pyyaml graphviz pillow
   ```

## Usage

Basic usage:
```bash
python yaml_to_tree.py hebrew-lineage.yml
```

Specify output filename and format:
```bash
python yaml_to_tree.py hebrew-lineage.yml -o my_tree -f png
```

### Command-line Options

- `yaml_file`: Path to the YAML file (required)
- `-o, --output`: Output file name without extension (default: tree_diagram)
- `-f, --format`: Output format: png, pdf, svg, jpg (default: png)

## Example

Convert the Hebrew lineage YAML file to a PNG image:
```bash
python yaml_to_tree.py hebrew-lineage.yml -o hebrew_tree
```

This will create `hebrew_tree.png` with a visual representation of the genealogical tree.

## Features

- Parses nested YAML structures of any depth
- Creates hierarchical tree diagrams with Graphviz
- Supports multiple output formats (PNG, PDF, SVG, JPG)
- Color-coded nodes (root node in coral, other nodes in light blue)
- High-resolution output (300 DPI)
- Handles Unicode characters (works with Portuguese, Hebrew, etc.)
