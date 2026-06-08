# FASTA Parser

Parses FASTA files and computes basic sequence statistics.

## Output
- Sequence ID
- Length (bp)
- Codon count
- GC content (%)

Results are saved to `Summary.csv` and printed to terminal.

## Usage
```bash
python fasta_parser.py sequences.fasta
```

## Requirements
```bash
pip install -r requirements.txt
```

## Example Output
Name of the FASTA file: sample.txt
+-----------------------------------------+----------+----------+-----------------+
| Sequence ID                             |   Length |   Codons |   GC content(%) |
+=========================================+==========+==========+=================+
| seq1 Homo sapiens BRCA1 gene fragment   |      136 |       45 |           40.44 |
+-----------------------------------------+----------+----------+-----------------+
| seq2 Mus musculus Beta-actin fragment   |       68 |       22 |           63.24 |
+-----------------------------------------+----------+----------+-----------------+
| seq3 Escherichia coli 16S rRNA fragment |       88 |       29 |           50    |
+-----------------------------------------+----------+----------+-----------------+
