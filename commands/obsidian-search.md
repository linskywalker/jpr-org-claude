---
description: Search across all Obsidian vaults using DuckDB + ripgrep for fast concept discovery.
---

# Obsidian Search

Search across all 34 indexed Obsidian vaults using the hybrid DuckDB + ripgrep approach.

## Arguments
- `$QUERY` - The search term or concept to find

## Steps

// turbo
1. Run the search:
```bash
cd "G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\db\obsidian-vault-db"
$env:Path = [System.Environment]::GetEnvironmentVariable("Path","Machine") + ";" + [System.Environment]::GetEnvironmentVariable("Path","User")
python obsidian_search.py "$QUERY"
```

## Options

### Search in specific vault:
```bash
python obsidian_search.py "$QUERY" -v "VaultName"
```

### Regex search:
```bash
python obsidian_search.py "$QUERY" -r
```

### Case sensitive:
```bash
python obsidian_search.py "$QUERY" -c
```

### List all vaults:
```bash
python obsidian_search.py --vaults
```
