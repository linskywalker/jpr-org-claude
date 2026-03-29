# /wsl-troubleshoot - WSL Error Diagnosis and Fix

Diagnose and fix common WSL (Windows Subsystem for Linux) errors, especially those affecting Claude Code hooks.

## Common Errors This Command Handles

1. **Unknown key in wsl.conf** - `Unknown key 'automount.crossDistro'`
2. **bash not found** - `execvpe(/bin/bash) failed: No such file or directory`
3. **Stop hook errors** - Claude Code stop hook failures related to WSL
4. **Default distro issues** - Wrong default distribution (e.g., docker-desktop instead of Ubuntu)

## Usage
```
/wsl-troubleshoot                    # Interactive diagnosis
/wsl-troubleshoot <error_message>    # Diagnose specific error
```

## Diagnostic Workflow

### Step 1: Gather System Information

Run these PowerShell commands to collect WSL status:

```powershell
# Check WSL version and default distro
wsl --status

# List all installed distributions
wsl -l -v

# Check Windows version (WSL2 requires Windows 10 build 19041+)
winver
```

**Expected output analysis:**
| Output | Status | Action |
|--------|--------|--------|
| `既定のバージョン: 2` | Good | WSL2 is active |
| `既定のバージョン: 1` | Warning | Consider upgrading to WSL2 |
| `既定のディストリビューション: docker-desktop` | Problem | Change default to Ubuntu |
| `既定のディストリビューション: Ubuntu` | Good | Correct default |

### Step 2: Check Distribution Configuration

For each distribution, check wsl.conf:

```powershell
# For Ubuntu
wsl -d Ubuntu -e cat /etc/wsl.conf

# For docker-desktop (if issues persist)
wsl -d docker-desktop -e cat /etc/wsl.conf
```

**Known problematic settings:**
- `automount.crossDistro` - Not supported in older WSL versions
- Missing `[boot]` section - May cause systemd issues

### Step 3: Common Fixes

#### Fix 1: Change Default Distribution
```powershell
wsl --set-default Ubuntu
```

#### Fix 2: Remove Problematic wsl.conf Settings
```powershell
# Remove crossDistro setting (if exists)
wsl -d Ubuntu -e sudo sed -i '/crossDistro/d' /etc/wsl.conf
```

#### Fix 3: Restart WSL
```powershell
wsl --shutdown
wsl
```

#### Fix 4: Reset Password (if sudo fails)
```powershell
wsl -d Ubuntu -u root
passwd <username>
exit
```

#### Fix 5: Reinstall Distribution (last resort)
```powershell
# WARNING: This deletes all data in the distribution!
wsl --unregister Ubuntu
wsl --install -d Ubuntu
```

### Step 4: Verify Fix

```powershell
# Confirm default is correct
wsl --status

# Test Ubuntu starts correctly
wsl -d Ubuntu -e echo "WSL is working!"

# Test bash is accessible
wsl -d Ubuntu -e which bash
```

## Error-Specific Solutions

### Error: `Unknown key 'automount.crossDistro'`

**Root Cause:**
- The `automount.crossDistro` setting exists in a wsl.conf file
- This setting is not recognized by the current WSL version
- Often caused by copying settings from newer WSL documentation

**Solution:**
1. Identify which distribution has the problematic setting
2. Remove the setting or upgrade WSL

```powershell
# Check if setting exists
wsl -d Ubuntu -e grep -r "crossDistro" /etc/wsl.conf

# Remove if found
wsl -d Ubuntu -e sudo sed -i '/crossDistro/d' /etc/wsl.conf
```

### Error: `execvpe(/bin/bash) failed: No such file or directory`

**Root Cause:**
- The bash shell is missing or corrupted
- The distribution filesystem is damaged
- Wrong distribution is being accessed

**Solution:**
1. First, check if correct distribution is default
2. If bash is truly missing, reinstall the distribution

```powershell
# Try accessing bash directly
wsl -d Ubuntu -e /bin/bash -c "echo test"

# If fails, reinstall
wsl --unregister Ubuntu
wsl --install -d Ubuntu
```

### Error: `Stop hook error` in Claude Code

**Root Cause:**
- Claude Code uses WSL for certain operations
- If default distro is docker-desktop (which has limited shell), hooks fail

**Solution:**
```powershell
wsl --set-default Ubuntu
```

## Decision Tree

```
WSL Error Occurred
       │
       ▼
┌──────────────────────┐
│ Run: wsl --status    │
│ Run: wsl -l -v       │
└──────────────────────┘
       │
       ▼
┌──────────────────────────────────────┐
│ Is default distro "docker-desktop"? │
└──────────────────────────────────────┘
       │
   Yes │                    No
       ▼                     ▼
┌─────────────────┐  ┌─────────────────────┐
│ wsl --set-      │  │ Check wsl.conf for  │
│ default Ubuntu  │  │ problematic settings│
└─────────────────┘  └─────────────────────┘
       │                     │
       ▼                     ▼
┌─────────────────┐  ┌─────────────────────┐
│ Test: wsl -d    │  │ Remove bad settings │
│ Ubuntu          │  │ or reinstall distro │
└─────────────────┘  └─────────────────────┘
       │                     │
       └──────────┬──────────┘
                  ▼
         ┌───────────────┐
         │ wsl --shutdown│
         │ wsl           │
         └───────────────┘
                  │
                  ▼
         ┌───────────────┐
         │ Test Claude   │
         │ Code again    │
         └───────────────┘
```

## Reference: Healthy wsl.conf Example

```ini
[boot]
systemd=true

[user]
default=your_username

[interop]
enabled=true
appendWindowsPath=true
```

## Glossary

| Term | Meaning |
|------|---------|
| WSL | Windows Subsystem for Linux - Linuxをwindows上で動かす仕組み |
| Distribution | Linuxの種類（Ubuntu, Debianなど） |
| wsl.conf | WSLの設定ファイル（/etc/wsl.conf） |
| systemd | Linuxのサービス管理システム |
| bash | Linuxのコマンドシェル |
| hook | 特定タイミングで自動実行される処理 |

## Related Files

- Session log: `it-trouble-wsl_stop-hook-error-fix_2026-01-21_v01.md`
- Location: `G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\obsidian\obsidian_db\obsidian_md_only\IT_tool\IT-trouble\general\`

---

Created: 2026-01-21
Based on: Real troubleshooting session resolving Claude Code stop hook WSL error
