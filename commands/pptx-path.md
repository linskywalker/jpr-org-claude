# /pptx-path - Get Local Path of Opened PowerPoint

Get the local file path of the currently opened PowerPoint presentation.
Converts SharePoint URL to local OneDrive sync path.

## Execution (Windows)

**Step 1: Create temp PowerShell script and execute**

```powershell
# Create temp script to avoid encoding/escaping issues
$tempScript = @'
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
$ppt = [Runtime.InteropServices.Marshal]::GetActiveObject('PowerPoint.Application')
$path = $ppt.ActivePresentation.FullName
Write-Output $path
'@

$tempFile = [System.IO.Path]::GetTempFileName() + ".ps1"
$tempScript | Out-File -FilePath $tempFile -Encoding UTF8
powershell.exe -NoProfile -ExecutionPolicy Bypass -File $tempFile
Remove-Item $tempFile
```

**Simplified one-liner (use temp file approach):**
```bash
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "<temp_script_path>"
```

## SharePoint URL to Local Path Conversion

| SharePoint Pattern | Local Path |
|-------------------|------------|
| `https://<tenant>.sharepoint.com/Shared Documents/<path>` | `G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\<path>` |

**Example:**
- SharePoint: `https://osamumiyashita.sharepoint.com/Shared Documents/4000_営業資料/file.pptx`
- Local: `G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\4000_営業資料\file.pptx`

## Implementation Steps

1. **Create temp PowerShell script** with UTF-8 encoding
2. **Execute script** to get presentation path
3. **Parse result:**
   - If starts with `https://`: Convert SharePoint URL to local path
   - If starts with drive letter: Use as-is (already local)
4. **Clean up** temp script
5. **Return** local file path

## Notes

- The Python script (`get_pptx_local_path.py`) has Japanese encoding issues in bash
- PowerShell script file approach handles UTF-8 correctly
- Always use `-File` parameter (not `-Command`) for proper encoding
- SharePoint "Shared Documents" maps to OneDrive root
