---
description: Index all Obsidian vaults from Obsidian's config file into DuckDB for searching.
---

# Obsidian Vault Indexer

Indexes all 34 registered Obsidian vaults from `obsidian.json` into DuckDB.

## Steps

// turbo
1. Run the indexer:
```bash
cd "G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\db\obsidian-vault-db"
python obsidian_vault_indexer.py
```

2. Verify indexed vaults:
```bash
python obsidian_vault_indexer.py --list
```

## Output
- Database: `vaults.duckdb` with all vault and MD file metadata
- Ready for searching with `/obsidian-search`
