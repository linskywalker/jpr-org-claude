---
name: junction-link
version: 1.0.0
type: foundational
category: file-ops
description: Create Windows junction links (directory symlinks)
triggers: [junction, symlink, directory link, mklink, シンボリックリンク]
platform: windows
allowed-tools: [Bash]
inputs:
  link_path: string
  target_path: string
outputs:
  success: boolean
dependencies: []
---

# Junction Link

Create a junction link (directory symbolic link) to access a folder from another location.

## Command

```powershell
New-Item -ItemType Junction -Path '{link_path}' -Target '{target_path}'
```

## Parameters

| Parameter | Description |
|-----------|-------------|
| `link_path` | Where the junction will be created |
| `target_path` | The actual folder to link to |

## Verification

```powershell
Test-Path -Path '{link_path}' -PathType Container
```

## Notes

- Works only for directories (not files)
- No admin privileges required on same drive
- Changes reflect in both locations
- To remove: delete junction like normal folder
