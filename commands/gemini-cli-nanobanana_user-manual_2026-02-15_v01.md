# Nano Banana - Gemini CLI Image Generation Extension

Complete user manual for the `nanobanana` Gemini CLI extension (v1.0.10).

> **Repository:** https://github.com/gemini-cli-extensions/nanobanana
> **License:** Apache-2.0 | **Language:** TypeScript | **Stars:** 799

---

## Table of Contents

1. [Overview](#1-overview)
2. [Prerequisites](#2-prerequisites)
3. [Installation](#3-installation)
4. [Authentication](#4-authentication)
5. [Model Selection](#5-model-selection)
6. [Commands Reference](#6-commands-reference)
   - [/generate](#61-generate---text-to-image)
   - [/edit](#62-edit---image-editing)
   - [/restore](#63-restore---image-restoration)
   - [/icon](#64-icon---icon-generation)
   - [/pattern](#65-pattern---pattern--texture-generation)
   - [/story](#66-story---visual-storytelling)
   - [/diagram](#67-diagram---technical-diagrams)
   - [/nanobanana](#68-nanobanana---natural-language-router)
7. [Output & File Management](#7-output--file-management)
8. [Architecture](#8-architecture)
9. [Troubleshooting](#9-troubleshooting)
10. [Examples & Recipes](#10-examples--recipes)

---

## 1. Overview

Nano Banana is an MCP (Model Context Protocol) server extension for the Gemini CLI. It enables AI-powered image generation, editing, and manipulation directly from the command line using Google's Gemini image models.

### Core Capabilities

| Capability | Description |
|------------|-------------|
| **Text-to-Image** | Generate images from descriptive text prompts |
| **Image Editing** | Modify existing images with natural language instructions |
| **Image Restoration** | Enhance and repair old or damaged photos |
| **Icon Generation** | Create app icons, favicons, and UI elements in multiple sizes |
| **Pattern Generation** | Produce seamless patterns and textures for design |
| **Visual Storytelling** | Generate sequential images that tell a story (2-8 frames) |
| **Diagram Creation** | Create flowcharts, architecture diagrams, wireframes, and more |

---

## 2. Prerequisites

| Requirement | Minimum Version |
|-------------|-----------------|
| **Gemini CLI** | Installed and configured |
| **Node.js** | 18.0.0 or higher (20+ recommended) |
| **npm** | Bundled with Node.js |
| **API Key** | Google Gemini or Google AI API key |

### Verify Node.js

```bash
node --version   # Should show v18.x.x or higher
npm --version    # Should show 8.x.x or higher
```

---

## 3. Installation

### Install via Gemini CLI

```bash
gemini extensions install https://github.com/gemini-cli-extensions/nanobanana
```

After installation, **restart the Gemini CLI** to activate the extension.

### Verify Installation

After restarting, type any nanobanana command (e.g., `/generate`) to confirm the extension is loaded. The MCP server starts automatically via `StdioServerTransport`.

### Manual Build (Development)

```bash
git clone https://github.com/gemini-cli-extensions/nanobanana.git
cd nanobanana
npm install          # Runs postinstall: install-deps + build
npm run build        # Compile TypeScript → mcp-server/dist/
npm run typecheck    # Verify types
npm run lint         # ESLint check
```

---

## 4. Authentication

Nano Banana requires a Google API key. It searches for keys in this **priority order** (first found wins):

| Priority | Environment Variable | Recommended For |
|----------|---------------------|-----------------|
| 1 (Highest) | `NANOBANANA_GEMINI_API_KEY` | Dedicated key for nanobanana (Gemini API) |
| 2 | `NANOBANANA_GOOGLE_API_KEY` | Dedicated key for nanobanana (Vertex API) |
| 3 | `GEMINI_API_KEY` | Shared Gemini CLI key (fallback) |
| 4 (Lowest) | `GOOGLE_API_KEY` | Generic Google API key (fallback) |

### Setting Your API Key

**Windows (PowerShell):**
```powershell
$env:NANOBANANA_GEMINI_API_KEY = "your-api-key-here"
# Or persist in profile:
# Add to $PROFILE: $env:NANOBANANA_GEMINI_API_KEY = "your-api-key-here"
```

**macOS / Linux (Bash/Zsh):**
```bash
export NANOBANANA_GEMINI_API_KEY="your-api-key-here"
# Or persist in ~/.bashrc or ~/.zshrc
```

### Authentication Error

If no key is found, you will see:

```
ERROR: No valid API key found. Please set NANOBANANA_GEMINI_API_KEY,
NANOBANANA_GOOGLE_API_KEY, GEMINI_API_KEY, or GOOGLE_API_KEY environment variable.
```

---

## 5. Model Selection

Two Gemini image models are supported:

| Model | Env Value | Notes |
|-------|-----------|-------|
| `gemini-2.5-flash-image` | *(default - no env needed)* | Faster, lighter |
| `gemini-3-pro-image-preview` | `gemini-3-pro-image-preview` | Higher quality (Nano Banana Pro) |

### Switch to Pro Model

```bash
export NANOBANANA_MODEL=gemini-3-pro-image-preview
```

Reset to default:
```bash
unset NANOBANANA_MODEL
```

---

## 6. Commands Reference

### 6.1 `/generate` - Text-to-Image

Generate single or multiple images from a text prompt with optional style and variation controls.

**Syntax:**
```
/generate <prompt> [options]
```

**Options:**

| Option | Values | Default | Description |
|--------|--------|---------|-------------|
| `--count=N` | 1-8 | 1 | Number of images to generate |
| `--styles` | See below | *(none)* | Comma-separated artistic styles |
| `--variations` | See below | *(none)* | Comma-separated variation types |
| `--format` | `grid`, `separate` | `separate` | Output as grid or separate files |
| `--seed=N` | Integer | *(random)* | Seed for reproducible results |
| `--preview` | Flag | Off | Auto-open images in default viewer |

**Available Styles (10):**
`photorealistic`, `watercolor`, `oil-painting`, `sketch`, `pixel-art`, `anime`, `vintage`, `modern`, `abstract`, `minimalist`

**Available Variations (7):**
`lighting`, `angle`, `color-palette`, `composition`, `mood`, `season`, `time-of-day`

**Examples:**
```
/generate A serene mountain lake at sunset
/generate A futuristic city skyline --count=4 --styles="watercolor,pixel-art"
/generate A cat wearing a hat --variations="lighting,angle" --preview
/generate Abstract geometric pattern --styles="minimalist" --seed=42
```

**Batch Behavior:**
When styles and/or variations are specified, nanobanana generates combinatorial expansions:
- 2 styles = 2 images (each style applied to the base prompt)
- 2 styles + `lighting` variation = 4 images (2 styles x 2 lighting variants)

---

### 6.2 `/edit` - Image Editing

Modify an existing image based on a text prompt.

**Syntax:**
```
/edit <filename> "<edit instructions>" [--preview]
```

**Required Arguments:**

| Argument | Description |
|----------|-------------|
| `filename` | Path or name of the input image |
| `edit instructions` | Natural language description of desired edits |

**File Search Paths:**
The extension searches for input files in this order:
1. Absolute path (if provided)
2. Current working directory
3. `./images/`
4. `./input/`
5. `./nanobanana-output/`
6. `~/Downloads/`
7. `~/Desktop/`

**Examples:**
```
/edit photo.jpg "Remove the background and replace with a beach scene"
/edit portrait.png "Add sunglasses and a hat" --preview
/edit /path/to/image.jpg "Make it look like a watercolor painting"
```

---

### 6.3 `/restore` - Image Restoration

Enhance and repair old or damaged photos.

**Syntax:**
```
/restore <filename> "<restoration instructions>" [--preview]
```

**Examples:**
```
/restore old_photo.jpg "Remove scratches and enhance colors"
/restore damaged.png "Repair torn edges and improve sharpness" --preview
/restore faded_picture.jpg "Restore original colors and remove noise"
```

---

### 6.4 `/icon` - Icon Generation

Generate app icons, favicons, and UI elements in multiple sizes and formats.

**Syntax:**
```
/icon <prompt> [options]
```

**Options:**

| Option | Values | Default | Description |
|--------|--------|---------|-------------|
| `--sizes` | `16,32,64,128,256,512,1024` | *(single)* | Comma-separated pixel sizes |
| `--type` | `app-icon`, `favicon`, `ui-element` | `app-icon` | Icon category |
| `--style` | `flat`, `skeuomorphic`, `minimal`, `modern` | `modern` | Visual style |
| `--format` | `png`, `jpeg` | `png` | Output format |
| `--background` | `transparent`, `white`, `black`, or color name | `transparent` | Background |
| `--corners` | `rounded`, `sharp` | `rounded` | Corner style |
| `--preview` | Flag | Off | Auto-open in viewer |

**Examples:**
```
/icon A rocket ship logo for a startup
/icon Weather app icon --sizes="64,128,256,512" --style="flat" --background="white"
/icon Minimalist chat bubble --type="favicon" --sizes="16,32" --corners="sharp"
```

---

### 6.5 `/pattern` - Pattern & Texture Generation

Generate seamless patterns and textures for backgrounds and design elements.

**Syntax:**
```
/pattern <prompt> [options]
```

**Options:**

| Option | Values | Default | Description |
|--------|--------|---------|-------------|
| `--size` | `WxH` (e.g., `256x256`, `512x512`) | `256x256` | Tile dimensions |
| `--type` | `seamless`, `texture`, `wallpaper` | `seamless` | Pattern category |
| `--style` | `geometric`, `organic`, `abstract`, `floral`, `tech` | `abstract` | Visual style |
| `--density` | `sparse`, `medium`, `dense` | `medium` | Element density |
| `--colors` | `mono`, `duotone`, `colorful` | `colorful` | Color scheme |
| `--repeat` | `tile`, `mirror` | `tile` | Tiling method |
| `--preview` | Flag | Off | Auto-open in viewer |

**Examples:**
```
/pattern Japanese wave pattern --style="organic" --colors="duotone"
/pattern Circuit board texture --style="tech" --density="dense" --size="512x512"
/pattern Floral wallpaper --type="wallpaper" --style="floral" --repeat="mirror"
```

---

### 6.6 `/story` - Visual Storytelling

Generate a sequence of related images that tell a visual story or show a process.

**Syntax:**
```
/story <prompt> [options]
```

**Options:**

| Option | Values | Default | Description |
|--------|--------|---------|-------------|
| `--steps` | 2-8 | 4 | Number of sequential images |
| `--type` | `story`, `process`, `tutorial`, `timeline` | `story` | Sequence category |
| `--style` | `consistent`, `evolving` | `consistent` | Visual continuity mode |
| `--layout` | `separate`, `grid`, `comic` | `separate` | Output layout |
| `--transition` | `smooth`, `dramatic`, `fade` | `smooth` | Transition style |
| `--format` | `storyboard`, `individual` | `individual` | Output format |
| `--preview` | Flag | Off | Auto-open in viewer |

**Consistency Rules:**
When `--style=consistent`, the model maintains across all frames:
- Same color palette and typography
- Consistent character design (clothing, proportions, features)
- Uniform art style, shading, and line work
- Coherent visual mood and composition

**Examples:**
```
/story A seed growing into a tree through seasons --steps=4 --type="timeline"
/story How to make pour-over coffee --steps=6 --type="tutorial" --layout="grid"
/story A day in the life of a cat --steps=8 --type="story" --style="consistent"
/story Software deployment pipeline --type="process" --layout="comic"
```

---

### 6.7 `/diagram` - Technical Diagrams

Generate technical diagrams, flowcharts, and architectural mockups from text descriptions.

**Syntax:**
```
/diagram <prompt> [options]
```

**Options:**

| Option | Values | Default | Description |
|--------|--------|---------|-------------|
| `--type` | `flowchart`, `architecture`, `network`, `database`, `wireframe`, `mindmap`, `sequence` | `flowchart` | Diagram type |
| `--style` | `professional`, `clean`, `hand-drawn`, `technical` | `professional` | Visual style |
| `--layout` | `horizontal`, `vertical`, `hierarchical`, `circular` | `hierarchical` | Layout direction |
| `--complexity` | `simple`, `detailed`, `comprehensive` | `detailed` | Detail level |
| `--colors` | `mono`, `accent`, `categorical` | `accent` | Color scheme |
| `--annotations` | `minimal`, `detailed` | `detailed` | Annotation density |
| `--preview` | Flag | Off | Auto-open in viewer |

**Examples:**
```
/diagram User authentication flow --type="flowchart" --layout="vertical"
/diagram Microservices architecture for an e-commerce platform --type="architecture"
/diagram Database schema for a blog --type="database" --complexity="comprehensive"
/diagram Mobile app wireframe for a chat app --type="wireframe" --style="hand-drawn"
/diagram CI/CD pipeline --type="sequence" --layout="horizontal"
```

---

### 6.8 `/nanobanana` - Natural Language Router

A flexible natural language interface that automatically routes requests to the most appropriate specialized tool.

**Syntax:**
```
/nanobanana <natural language request>
```

**Routing Logic:**

| User Intent | Routes To |
|-------------|-----------|
| Image generation requests | `generate_image` |
| "Edit this image..." | `edit_image` |
| "Restore / enhance..." | `restore_image` |
| "Create an icon / favicon..." | `generate_icon` |
| "Make a pattern / texture..." | `generate_pattern` |
| "Tell a visual story..." | `generate_story` |
| "Draw a diagram / flowchart..." | `generate_diagram` |

**Examples:**
```
/nanobanana Create a watercolor painting of Tokyo at night
/nanobanana Make me a set of app icons for a fitness tracker
/nanobanana I need a flowchart showing the order fulfillment process
/nanobanana Generate 4 variations of a mountain landscape in different seasons
```

---

## 7. Output & File Management

### Output Directory

All generated images are saved to:
```
<current_working_directory>/nanobanana-output/
```

The directory is created automatically if it does not exist.

### File Naming

Filenames are derived from the prompt text:

| Step | Example |
|------|---------|
| Original prompt | `"A Beautiful Mountain Sunset!"` |
| Lowercase | `a beautiful mountain sunset` |
| Remove special chars | `a beautiful mountain sunset` |
| Spaces → underscores | `a_beautiful_mountain_sunset` |
| Truncate to 32 chars | `a_beautiful_mountain_sunset` |
| Add extension | `a_beautiful_mountain_sunset.png` |

### Duplicate Prevention

If a file with the same name exists, a counter suffix is appended:

```
a_beautiful_mountain_sunset.png      ← First
a_beautiful_mountain_sunset_1.png    ← Second
a_beautiful_mountain_sunset_2.png    ← Third
```

### Input File Search

When `/edit` or `/restore` needs an input file, it searches these paths in order:

1. Absolute path (if given)
2. Current working directory (`cwd`)
3. `cwd/images/`
4. `cwd/input/`
5. `cwd/nanobanana-output/`
6. `~/Downloads/`
7. `~/Desktop/`

### Image Preview

Use `--preview` on any command to auto-open the generated image:

| Platform | Command Used |
|----------|-------------|
| macOS | `open "<filepath>"` |
| Windows | `start "" "<filepath>"` |
| Linux | `xdg-open "<filepath>"` |

Preview failures are non-blocking — image generation completes even if the viewer fails to open.

---

## 8. Architecture

### Extension Manifest (`gemini-extension.json`)

```json
{
  "name": "nanobanana",
  "version": "1.0.10",
  "mcpServers": {
    "nanobanana": {
      "command": "node",
      "args": ["${extensionPath}/mcp-server/dist/index.js"]
    }
  },
  "contextFileName": "GEMINI.md"
}
```

- **MCP Server**: Launched as a Node.js subprocess via stdio transport
- **Context File**: `GEMINI.md` is injected into the Gemini CLI system prompt, providing quality guidelines for image generation

### Component Diagram

```
User Input
    │
    ▼
┌──────────────────┐
│  Gemini CLI       │
│  (Host Process)   │
└────────┬─────────┘
         │ TOML commands parse args
         ▼
┌──────────────────┐
│  commands/*.toml  │  ← LLM-based argument validation
│  (8 definitions)  │     No custom parser code needed
└────────┬─────────┘
         │ Calls MCP tool
         ▼
┌──────────────────┐
│  NanoBananaServer │  ← index.ts (MCP Server)
│  @mcp/sdk         │     StdioServerTransport
│  8 tool handlers  │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐     ┌──────────────────┐
│  ImageGenerator   │────▶│  FileHandler      │
│  @google/genai    │     │  Smart naming     │
│  Gemini API calls │     │  Duplicate check  │
│  Batch expansion  │     │  Base64 I/O       │
│  Base64 validation│     │  Multi-path search│
└──────────────────┘     └──────────────────┘
         │
         ▼
   Gemini Image API
   (gemini-2.5-flash-image
    or gemini-3-pro-image-preview)
```

### Source Files

| File | Lines | Responsibility |
|------|-------|----------------|
| `mcp-server/src/index.ts` | ~500 | MCP server, tool registration, request routing |
| `mcp-server/src/imageGenerator.ts` | ~300 | Gemini API calls, prompt expansion, preview handling |
| `mcp-server/src/fileHandler.ts` | ~100 | File I/O, naming, search, base64 encode/decode |
| `mcp-server/src/types.ts` | ~70 | TypeScript interfaces for all request/response types |

### TypeScript Interfaces

```typescript
interface ImageGenerationRequest {
  prompt: string
  inputImage?: string
  outputCount?: number
  mode: 'generate' | 'edit' | 'restore'
  styles?: string[]
  variations?: string[]
  format?: 'grid' | 'separate'
  fileFormat?: 'png' | 'jpeg'
  seed?: number
  preview?: boolean
  noPreview?: boolean
}

interface ImageGenerationResponse {
  success: boolean
  message: string
  generatedFiles?: string[]
  error?: string
}

interface AuthConfig {
  apiKey: string
  keyType: 'GEMINI_API_KEY' | 'GOOGLE_API_KEY'
}
```

---

## 9. Troubleshooting

### Common Issues

| Symptom | Cause | Solution |
|---------|-------|----------|
| `ERROR: No valid API key found` | No API key in environment | Set `NANOBANANA_GEMINI_API_KEY` env var |
| Extension not recognized | CLI not restarted after install | Restart the Gemini CLI |
| `Invalid option(s) found` | Typo in command options | Check the valid options listed in the error message |
| Image file not found (`/edit`, `/restore`) | File not in search paths | Use absolute path or place file in `cwd`, `~/Downloads`, or `~/Desktop` |
| Short/corrupted image output | Base64 data too short (<1000 chars) | Retry generation; may be a transient API issue |
| Preview not opening | Missing system viewer | Install a default image viewer for your OS |
| `postinstall` build failure | Node.js version too old | Upgrade to Node.js 18+ (20+ recommended) |

### Debug Logging

The MCP server outputs debug messages to `stderr`:

```
DEBUG - Using image model: gemini-2.5-flash-image
DEBUG - Opened preview for: /path/to/image.png
DEBUG - Skipping short data that may not be image: 500 characters
```

These messages appear in the Gemini CLI's debug output (not in normal user output).

### Build Commands

```bash
npm run clean       # Remove dist/ and node_modules/
npm run build       # Compile TypeScript
npm run typecheck   # Type verification only
npm run lint        # ESLint check
npm run preflight   # Full clean + ci + format + lint + build + typecheck
```

---

## 10. Examples & Recipes

### Recipe 1: Brand Asset Kit

Generate a complete set of brand assets:

```
/icon My company logo - a stylized letter M --sizes="16,32,64,128,256,512,1024" --style="flat" --format="png"
/pattern Brand pattern using the letter M motif --style="geometric" --colors="duotone" --size="512x512"
/generate Brand hero image with the letter M theme --styles="modern,minimalist" --count=4
```

### Recipe 2: Product Documentation

Create visual documentation for a software product:

```
/diagram User registration and login flow --type="flowchart" --style="professional"
/diagram System architecture with microservices --type="architecture" --complexity="comprehensive"
/diagram Database entity relationship diagram --type="database" --layout="hierarchical"
/story How a user completes checkout --steps=6 --type="process" --layout="grid"
```

### Recipe 3: Social Media Content

Generate multiple variations for social media:

```
/generate Inspirational quote background with nature theme --count=8 --styles="watercolor,modern,vintage,minimalist" --variations="color-palette,mood"
/pattern Instagram story background texture --type="wallpaper" --style="abstract" --colors="colorful"
```

### Recipe 4: Photo Restoration Workflow

Restore and enhance an old photograph:

```
/restore old_family_photo.jpg "Remove scratches, fix color fading, and sharpen details"
/edit nanobanana-output/old_family_photo.png "Colorize this black and white photo naturally" --preview
```

### Recipe 5: App Design Mockups

Create wireframes and UI elements:

```
/diagram Mobile app main screen wireframe --type="wireframe" --style="hand-drawn" --complexity="detailed"
/icon Navigation bar icons set - home, search, profile, settings --sizes="32,64" --type="ui-element" --style="minimal"
/generate App splash screen with gradient background and logo placeholder --styles="modern"
```

---

## Quick Reference Card

| Command | Purpose | Key Options |
|---------|---------|-------------|
| `/generate` | Text → Image | `--count`, `--styles`, `--variations`, `--seed` |
| `/edit` | Modify image | `filename`, `"instructions"` |
| `/restore` | Repair image | `filename`, `"instructions"` |
| `/icon` | Icons/favicons | `--sizes`, `--type`, `--style`, `--background` |
| `/pattern` | Patterns/textures | `--type`, `--style`, `--density`, `--colors` |
| `/story` | Image sequences | `--steps`, `--type`, `--layout`, `--transition` |
| `/diagram` | Technical diagrams | `--type`, `--style`, `--layout`, `--complexity` |
| `/nanobanana` | Natural language | *(auto-routes to best tool)* |

**Global flag:** `--preview` — available on all commands to auto-open output.

---

*Manual generated: 2026-02-15 | Source: https://github.com/gemini-cli-extensions/nanobanana (v1.0.10)*
