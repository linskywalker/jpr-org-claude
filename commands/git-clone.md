# /git-clone - Git Repository Safety Checker & Cloner

Analyze a GitHub repository for safety (malware check), then clone it to the designated local directory.

## Usage

```
/git-clone <github_url>                          # Clone to default directory
/git-clone <github_url> <target_directory>       # Clone to custom directory
```

## Default Clone Directory

```
G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\git-hub_clone
```

## Instructions

When user provides: `$ARGUMENTS`

### Step 1: Parse Arguments

- **Argument 1 (required):** GitHub repository URL (e.g., `https://github.com/user/repo`)
- **Argument 2 (optional):** Target directory path. If not provided, use the default clone directory above.

If `$ARGUMENTS` is empty, ask the user:

1. "What is the GitHub repository URL to clone?"
2. "Where should it be cloned? (Press Enter for default: `git-hub_clone` directory)"

### Step 2: Malware / Safety Check

Perform a safety analysis of the repository by checking:

| Check Item | What to Look For |
|------------|-----------------|
| **Stars & Forks** | Low star count with suspicious code = higher risk |
| **Contributors** | Single anonymous contributor with no history = caution |
| **Repository Age** | Very new repos with complex code = suspicious |
| **File Contents** | Executable binaries, obfuscated code, suspicious scripts |
| **README Quality** | Legitimate projects typically have clear documentation |
| **Issues & PRs** | Active community engagement indicates legitimacy |
| **Code Review** | Look for data exfiltration, backdoors, credential theft |

**Output format:**

```markdown
## 🔍 Safety Analysis: [repo-name]

| Indicator | Details | Risk Level |
|-----------|---------|------------|
| ⭐ Stars | [count] | ✅/⚠️/❌ |
| 🍴 Forks | [count] | ✅/⚠️/❌ |
| 📝 Commits | [count] | ✅/⚠️/❌ |
| 👥 Contributors | [count] | ✅/⚠️/❌ |
| 📂 Contents | [description] | ✅/⚠️/❌ |
| 🔧 Executable Code | [yes/no + details] | ✅/⚠️/❌ |

**Overall Verdict:** ✅ Safe / ⚠️ Caution / ❌ Unsafe
```

### Step 3: Decision Gate

- If **Safe (✅):** Proceed to Step 4 automatically
- If **Caution (⚠️):** Ask user for confirmation before proceeding
- If **Unsafe (❌):** Stop and report the findings. Do NOT clone.

### Step 4: Clone Repository

```bash
git clone <github_url> "<target_directory>/<repo-name>"
```

### Step 5: Report Results

Report the clone result:

```markdown
## ✅ Clone Complete

- **Repository:** [name]
- **Location:** [full path]
- **Size:** [size]
- **Branch:** main
```

## Examples

### Example 1: Default directory

```
/git-clone https://github.com/user/awesome-project
```

Clones to: `G:\OneDrive - ...\git-hub_clone\awesome-project`

### Example 2: Custom directory

```
/git-clone https://github.com/user/my-tool C:\Projects\tools
```

Clones to: `C:\Projects\tools\my-tool`
