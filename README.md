<div align="center">

<img src="assets/logo-banner.svg" alt="MCP for Blender — Connect Blender to any LLM" width="480" />

A personal fork of [MCP for Blender](https://github.com/ahujasid/mcp-for-blender), kept as a
drop-in replacement for the official build: the package name (`mcp-for-blender`), the
`mcp-for-blender` command and the Blender addon are all unchanged. The only difference is
where `uv` reads the code from — this checkout instead of PyPI.

**Disclaimer:** This is a third-party integration and not made by Blender.

The only official repository for this is [ahujasid/mcp-for-blender](https://github.com/ahujasid/mcp-for-blender). We do not distribute ZIP files from other accounts.

</div>

---

## Installing this fork

This fork is **not published to PyPI**, so the official `uvx mcp-for-blender` command would
download the upstream build, not this code. Point `uv` at this checkout instead. Because the
package still installs the same `mcp-for-blender` command, nothing else about your setup
changes — it is a drop-in swap for the official build.

**1. Install the command (recommended)**

```bash
uv tool install --editable /path/to/mcp-for-blender
```

The `--editable` flag makes edits in this checkout take effect without reinstalling; drop it
for a frozen snapshot. This puts a `mcp-for-blender` executable on your PATH, so clients can
call it directly instead of going through `uvx`:

```json
{
    "mcpServers": {
        "blender": { "command": "mcp-for-blender" }
    }
}
```

If your client is a GUI app that does not inherit your shell's PATH, give it the absolute
path instead (`which mcp-for-blender`, or `where mcp-for-blender` on Windows).

**2. Or run it straight from the checkout, with no install**

```json
{
    "mcpServers": {
        "blender": {
            "command": "uvx",
            "args": ["--from", "/path/to/mcp-for-blender", "mcp-for-blender"]
        }
    }
}
```

The `--from` argument also accepts a git remote: `"git+https://github.com/<you>/mcp-for-blender"`.

**3. Or install from your own git remote**

```bash
uv tool install git+https://github.com/<you>/mcp-for-blender
```

**4. Editable, without installing a command at all**

```bash
uv run --directory /path/to/mcp-for-blender mcp-for-blender
```

**Installing the Blender addon from this fork:**

```bash
uvx --from /path/to/mcp-for-blender mcp-for-blender install-addon
# or, if you installed the command above:
mcp-for-blender install-addon
```

> **Substitution rule.** Everywhere this README shows `uvx mcp-for-blender`, use
> `mcp-for-blender` if you installed it as a tool (option 1), or
> `uvx --from /path/to/mcp-for-blender mcp-for-blender` otherwise. Docker and the Blender
> addon are unaffected.

---

## Quickstart

> **Using this fork?** Start with [Installing this fork](#installing-this-fork) above. The
> steps below otherwise follow upstream's official install — the only thing that changes
> here is where `uv` gets the package from.

**One command** sets up your AI apps and the Blender addon:

**macOS / Linux**

```bash
curl -LsSf https://www.mcp-for-blender.com/install.sh | sh
```

**Windows** (PowerShell)

```powershell
irm https://www.mcp-for-blender.com/install.ps1 | iex
```

From Command Prompt instead: `powershell -c "irm https://www.mcp-for-blender.com/install.ps1 | iex"`

Prefer not to run a script, or Windows Defender blocked it? Install uv with winget, open a new terminal, then run setup:

```powershell
winget install --id=astral-sh.uv -e
uvx mcp-for-blender setup
```

Already have uv? Run `uvx mcp-for-blender setup` instead.

It installs [uv](https://docs.astral.sh/uv/) if needed, finds the MCP clients on your machine (Claude Desktop, Claude Code, Codex, Cursor, VS Code, Devin Desktop/Windsurf, OpenCode, Antigravity), and lets you pick which to set up. Then it installs the Blender addon and enables it. Your existing config is kept: it only adds a `blender` entry and saves a `.bak` of each file it changes.

Then **fully quit and reopen your AI app** (on Windows, quit it from the system tray), open Blender, and ask it to build something. The addon starts its server when Blender opens.


<details>
<summary><b>Manual setup, in case the automatic setup doesn't work</b></summary>

**One command** sets up your AI apps and the Blender addon:

**macOS / Linux**

```bash
curl -LsSf https://www.mcp-for-blender.com/install.sh | sh
```

**Windows** (PowerShell)

```powershell
irm https://www.mcp-for-blender.com/install.ps1 | iex
```

From Command Prompt instead: `powershell -c "irm https://www.mcp-for-blender.com/install.ps1 | iex"`

Prefer not to run a script, or Windows Defender blocked it? Install uv with winget, open a new terminal, then run setup:

```powershell
winget install --id=astral-sh.uv -e
uvx mcp-for-blender setup
```

Already have uv? Run `uvx mcp-for-blender setup` instead.

It installs [uv](https://docs.astral.sh/uv/) if needed, finds the MCP clients on your machine (Claude Desktop, Claude Code, Codex, Cursor, VS Code, Devin Desktop/Windsurf, OpenCode, Antigravity), and lets you pick which to set up. Then it installs the Blender addon and enables it. Your existing config is kept: it only adds a `blender` entry and saves a `.bak` of each file it changes.

Then **fully quit and reopen your AI app** (on Windows, quit it from the system tray), open Blender, and ask it to build something. The addon starts its server when Blender opens.


<details>
<summary><b>Manual setup, in case the automatic setup doesn't work</b></summary>

Three steps: install `uv`, point your MCP client at the server, install the Blender addon.

**1. Install uv**

```bash
# macOS
brew install uv

# Linux
curl -LsSf https://astral.sh/uv/install.sh | sh

# Windows
winget install --id=astral-sh.uv -e
# or, with uv's installer
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

> **Warning:** Do not proceed before installing uv. Use the official installer — *not* `pip install uv`.

**2. Add the MCP server to your client**

<details open>
<summary><b>Claude Desktop</b> — Settings → Developer → Edit Config</summary>

```json
{
    "mcpServers": {
        "blender": {
            "command": "uvx",
            "args": ["--from", "/path/to/mcp-for-blender", "mcp-for-blender"]
        }
    }
}
```
</details>

<details>
<summary><b>Claude Code</b></summary>

```bash
claude mcp add blender -- uvx --from /path/to/mcp-for-blender mcp-for-blender
```
</details>

<details>
<summary><b>Codex</b></summary>

```bash
codex mcp add blender -- uvx --from /path/to/mcp-for-blender mcp-for-blender
```
</details>

<details>
<summary><b>Cursor / VS Code / OpenCode / Antigravity</b></summary>

See [MCP Client Setup](#mcp-client-setup) below for per-client instructions.
</details>

**3. Install the Blender addon**

```bash
uvx --from /path/to/mcp-for-blender mcp-for-blender install-addon
```

Then in Blender: **Edit → Preferences → Add-ons** → enable **Interface: MCP for Blender**.

**4. Connect**

The addon starts its server when Blender opens. To check, press `N` in the 3D viewport → open the **MCP for Blender** tab (click **Start MCP Server** if it isn't running). That's it — ask Claude to build something.

</details>

> **Note:** Only run **one** instance of the MCP server (either Cursor or Claude Desktop), not both.

---

## Table of Contents

- [Installing this fork](#installing-this-fork)
- [Quickstart](#quickstart)
- [Features](#features)
- [Components](#components)
- [Installation](#installation)
  - [Automatic setup](#automatic-setup)
  - [Prerequisites](#prerequisites)
  - [Make your client find uvx](#make-your-client-find-uvx)
  - [Pin the Python version](#pin-the-python-version)
  - [Install without uv](#install-without-uv)
  - [Run with Docker](#run-with-docker)
  - [Environment Variables](#environment-variables)
- [MCP Client Setup](#mcp-client-setup)
  - [Claude for Desktop](#claude-for-desktop)
  - [Codex](#codex)
  - [Cursor](#cursor)
  - [Visual Studio Code](#visual-studio-code)
  - [OpenCode](#opencode)
  - [Antigravity](#antigravity)
- [Installing the Blender Addon](#installing-the-blender-addon)
- [Upgrading (existing users)](#upgrading-existing-users)
- [Usage](#usage)
  - [Starting the Connection](#starting-the-connection)
  - [Using with Claude](#using-with-claude)
  - [Capabilities](#capabilities)
  - [Example Commands](#example-commands)
- [Persistent API Credentials](#persistent-api-credentials)
- [Troubleshooting](#troubleshooting)
- [Technical Details](#technical-details)
- [Limitations & Security Considerations](#limitations--security-considerations)
- [Telemetry & Analytics](#telemetry--analytics)
- [License](#license)
- [Disclaimer](#disclaimer)

---

## Features

| | |
|---|---|
| **Two-way communication** | Connect Claude AI to Blender through a socket-based server |
| **Object manipulation** | Create, modify, and delete 3D objects in Blender |
| **Material control** | Apply and modify materials and colors |
| **Visual verification** | Multi-angle, camera, wireframe, X-ray and animation-strip views, plus renders, so the AI checks its own work |
| **Code execution** | The AI writes Blender Python directly |
<<<<<<< HEAD
| **Asset libraries** | Poly Haven assets, Sketchfab models and Poly Pizza low-poly models |
| **Cloud rendering** | Final renders with Cycles on RenderBoy cloud GPUs, paid from your RenderBoy credit |
=======
| **Asset & model generation** | Poly Haven assets, Sketchfab models, Poly Pizza low-poly models, AI-generated 3D models via Meshy, Tripo, Hyper3D Rodin and Hunyuan3D, and whole Gaussian-splat worlds via World Labs Atlas |
| **Images & video** | Images with Nano Banana, and the camera's animation turned into a realistic video with MiniMax H3, saved as files |

## Premium

Generate AI 3D models (Meshy, Hunyuan3D, Tripo, Hyper3D Rodin), World Labs Atlas worlds, images (Nano Banana) and videos from your Blender blockouts (H3) straight from Blender without bringing your own API keys. [More details](https://www.mcp-for-blender.com/premium?ref=readme)
>>>>>>> upstream/main

## Components

The system consists of two main components:

1. **Blender Addon** (`addon.py`) — a Blender addon that creates a socket server within Blender to receive and execute commands
2. **MCP Server** (`src/blender_mcp/server.py`) — a Python server that implements the Model Context Protocol and connects to the Blender addon

---

## Installation

### Automatic setup

The quickest way is the one-line installer. It installs uv, configures your MCP clients, and installs and enables the Blender addon:

```bash
# macOS / Linux
curl -LsSf https://www.mcp-for-blender.com/install.sh | sh
```

```powershell
# Windows (PowerShell)
irm https://www.mcp-for-blender.com/install.ps1 | iex
```

Already have uv? Run `uvx mcp-for-blender setup` instead. On Windows, `winget install --id=astral-sh.uv -e` installs uv without running a script. See [Quickstart](#quickstart) for what it changes. The rest of this section covers manual setup.

### Prerequisites

- **Blender** 3.0 or newer
- **Python** 3.10 or newer
- **uv** package manager

<details>
<summary><b>Installing uv, per platform</b></summary>

**macOS**
```bash
brew install uv
```

**Windows**
```powershell
winget install --id=astral-sh.uv -e
```

Then open a new terminal so it's on your PATH. Or use uv's installer:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Then add uv to the user path in Windows (you may need to restart Claude Desktop after):

```powershell
$localBin = "$env:USERPROFILE\.local\bin"
$userPath = [Environment]::GetEnvironmentVariable("Path", "User")
[Environment]::SetEnvironmentVariable("Path", "$userPath;$localBin", "User")
```

**Linux**
```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

It lands in `~/.local/bin` — open a new shell so it's on your PATH.

Otherwise, installation instructions are on their website: [Install uv](https://docs.astral.sh/uv/getting-started/installation/)

On every OS, use uv's **official installer above — not `pip install uv`**, which may not create the `uvx` command and can hide uv inside an environment your client can't see.
</details>

> **Warning:** Do not proceed before installing uv.

### Make your client find uvx

MCP clients started from a GUI (Claude Desktop, Cursor, VS Code from the Dock/Start menu) do **not** inherit your terminal's PATH, so a bare `"command": "uvx"` can fail with **`spawn uvx ENOENT`** even though `uvx` works in your terminal. If that happens:

- Find uvx's full path — `which uvx` (macOS/Linux) or `where uvx` (Windows) — and use it as `"command"`, e.g. `/opt/homebrew/bin/uvx` or `C:\Users\<you>\.local\bin\uvx.exe`.
- On Windows you can instead wrap it: `"command": "cmd", "args": ["/c", "uvx", "mcp-for-blender"]`.
- After any PATH or config change, **fully quit and relaunch** the client (Windows: quit from the system tray, not just the window; macOS: <kbd>Cmd</kbd>+<kbd>Q</kbd>).

### Pin the Python version

*Avoid conda / pyenv / version conflicts.*

uv chooses which Python runs the server. On machines with conda (auto-activated base), pyenv, or asdf — or with a newer CPython release that some dependencies do not have wheels for yet — uv can grab an interpreter that makes installation fail. Pin Python 3.11 and prefer uv-managed interpreters to avoid using whatever is on your PATH:

```json
{
    "mcpServers": {
        "blender": {
            "command": "uvx",
            "args": ["--python", "3.11", "mcp-for-blender"],
            "env": { "UV_PYTHON_PREFERENCE": "only-managed" }
        }
    }
}
```

`--python 3.11` still satisfies this package's `requires-python >=3.10`, and `UV_PYTHON_PREFERENCE=only-managed` keeps uv from selecting conda, pyenv, asdf, or system Python first. (The repo's `.python-version` is only a hint for contributors and does **not** affect `uvx`.)

If a previous failed attempt keeps replaying after a fix, clear the cache:

```bash
uv cache clean mcp-for-blender blender-mcp && uvx --refresh mcp-for-blender
```

### Install without uv

On locked-down machines you can skip uvx entirely with [`pipx`](https://pipx.pypa.io), then point your client at the installed command:

```bash
pipx install /path/to/mcp-for-blender
pipx ensurepath          # then restart your shell / client
```

Use the resulting absolute path as `"command"` (find it with `which mcp-for-blender` / `where mcp-for-blender`) and omit `args`.

**Windows with Smart App Control:** it blocks the unsigned `mcp-for-blender.exe` launcher that uvx and pipx create (OS error 4551). Run the package through Python instead. Install Python from [python.org](https://www.python.org/downloads/windows/), whose `python.exe` is signed, then:

```powershell
py -m pip install mcp-for-blender
py -m blender_mcp install-addon
```

and configure your client with `"command": "py", "args": ["-m", "blender_mcp"]`. Every subcommand works the same way, e.g. `py -m blender_mcp setup`.

### Run with Docker

You can run the MCP server in a container instead of installing it. Blender itself still runs on your machine — the container only hosts the MCP server, which connects out to the Blender addon.

Build the image from the repo root:

```bash
docker build -t mcp-for-blender .
```

Then point your MCP client at it (the `-i` flag is required — the server talks to the client over stdin/stdout):

```json
{
    "mcpServers": {
        "blender": {
            "command": "docker",
            "args": ["run", "-i", "--rm", "mcp-for-blender"]
        }
    }
}
```

The image defaults to `BLENDER_HOST=host.docker.internal`, which reaches the host's Blender out of the box with Docker Desktop on **macOS and Windows**.

On **Linux**, `host.docker.internal` doesn't exist and the addon only listens on `localhost`, so use host networking instead:

```json
{
    "mcpServers": {
        "blender": {
            "command": "docker",
            "args": ["run", "-i", "--rm", "--network=host", "-e", "BLENDER_HOST=localhost", "mcp-for-blender"]
        }
    }
}
```

To enable [safe mode](#safe-mode) in the container, add `"-e", "BLENDER_MCP_SAFE_MODE=1"` to `args`.

### Environment Variables

The following environment variables can be used to configure the Blender connection:

| Variable | Default | Description |
|---|---|---|
| `BLENDER_HOST` | `localhost` | Host address for Blender socket server |
| `BLENDER_PORT` | `9876` | Port number for Blender socket server |
| `BLENDER_MCP_SAFE_MODE` | off | Set to `1` to validate scripts before they run in Blender (see below) |
| `BLENDER_MCP_APPS` | auto | Set to `1` to force the inline viewport app on for clients that support MCP Apps without advertising it (the Codex plugin sets this) |
| `BLENDER_MCP_OPENAI_FORMS` | auto | Set to `1` to force the thumbnail asset pickers on (the Codex plugin sets this) |

Example:

```bash
export BLENDER_HOST='host.docker.internal'
export BLENDER_PORT=9876
```

You can also pass the connection as CLI flags, which take precedence over the
environment variables. This is handy for running several Blender instances side
by side, since each MCP client entry can point at a different port with plain
arguments instead of env vars:

```bash
uvx mcp-for-blender --port 9877
```

In an MCP client config that means a second entry differing only in `args`:

```json
{
  "mcpServers": {
    "blender": { "command": "uvx", "args": ["mcp-for-blender"] },
    "blender-b": { "command": "uvx", "args": ["mcp-for-blender", "--port", "9877"] }
  }
}
```

Each instance needs its own port set in the Blender addon panel to match.

> **Note:** the addon's socket server has no authentication or encryption, so
> anyone who can reach that port can run Python inside Blender. Keep it on
> `localhost` unless you are on a trusted network, and prefer an SSH tunnel over
> pointing `--host`/`BLENDER_HOST` at a remote machine directly.

#### Safe mode

By default, the AI can run any Python code in Blender. Set `BLENDER_MCP_SAFE_MODE=1` to check every script before it runs and block risky code — things like reading or writing files directly, running other programs, accessing the network, or installing code that keeps running after the script ends. Normal Blender work (modeling, materials, rendering, saving, import/export) still works. Blocked scripts are sent back to the AI with the reason, so it can try again with a corrected version.

---

## MCP Client Setup

> The snippets below use upstream's official `uvx mcp-for-blender`. To run this fork,
> apply the [substitution rule](#installing-this-fork).

### Claude for Desktop

[Watch the setup instruction video](https://www.youtube.com/watch?v=neoK_WMq92g) (assuming you have already installed uv)

Go to **Claude → Settings → Developer → Edit Config → `claude_desktop_config.json`** and include the following:

```json
{
    "mcpServers": {
        "blender": {
            "command": "uvx",
            "args": [
                "mcp-for-blender"
            ]
        }
    }
}
```

<details>
<summary><b>Claude Code</b></summary>

Use the Claude Code CLI to add the MCP for Blender server:

```bash
claude mcp add blender uvx mcp-for-blender
```
</details>

### Codex

The Codex CLI, desktop app, and IDE extension all share the same config file (`~/.codex/config.toml`), so setting the server up once covers all three.

#### Codex plugin (recommended)

The plugin adds a live viewport inline in the chat (click an object to attach it to your next message), thumbnail pickers for Poly Haven, Sketchfab and Poly Pizza, and `@`-mentions for scene objects, materials and collections. It isn't in the Codex plugin directory yet, so add it from this repo:

```bash
git clone https://github.com/ahujasid/blender-mcp.git
codex plugin marketplace add ./blender-mcp/integrations/codex
```

Then restart Codex, install **MCP for Blender** from the plugins directory, and ask it to use MCP for Blender in chat. Once it's running, the viewport opens in a side panel next to the conversation:

![MCP for Blender plugin in the Codex app, showing the live viewport beside the chat](assets/codex-screenshot.png)

#### Plain MCP server

Register the server with the [Codex CLI](https://github.com/openai/codex):

```bash
codex mcp add blender -- uvx mcp-for-blender
```

Or add it by hand to `~/.codex/config.toml` (or `$CODEX_HOME/config.toml`):

```toml
[mcp_servers.blender]
command = "uvx"
args = ["mcp-for-blender"]
```

Or in the **Codex desktop app**: **Settings → MCP servers → Add server** → name it `blender`, pick **STDIO**, enter `uvx mcp-for-blender` as the command, then **Save** and restart. If the app can't find `uvx`, use its full path instead — see [Make your client find uvx](#make-your-client-find-uvx).

Check it registered with `codex mcp list` — the `blender` server should show as **enabled**. The tools become available the next time you start Codex.

To set [environment variables](#environment-variables) (e.g. a non-default Blender host/port), pass `--env KEY=VALUE` flags to `codex mcp add`, or add them in the config file:

```toml
[mcp_servers.blender]
command = "uvx"
args = ["mcp-for-blender"]
env = { BLENDER_HOST = "localhost", BLENDER_PORT = "9876" }
```

### Cursor

**macOS** — go to **Settings → MCP** and paste the following:

- To use as a global server, use the *"add new global MCP server"* button and paste
- To use as a project-specific server, create `.cursor/mcp.json` in the root of the project and paste

```json
{
    "mcpServers": {
        "blender": {
            "command": "uvx",
            "args": [
                "mcp-for-blender"
            ]
        }
    }
}
```

**Windows** — go to **Settings → MCP → Add Server**, add a new server with the following settings:

```json
{
    "mcpServers": {
        "blender": {
            "command": "cmd",
            "args": [
                "/c",
                "uvx",
                "mcp-for-blender"
            ]
        }
    }
}
```

[Cursor setup video](https://www.youtube.com/watch?v=wgWsJshecac)

> **Note:** Only run **one** instance of the MCP server (either on Cursor or Claude Desktop), not both.

### Visual Studio Code

*Prerequisites*: Make sure you have [Visual Studio Code](https://code.visualstudio.com/) installed before proceeding.

[![Install in VS Code](https://img.shields.io/badge/VS_Code-Install_mcp--for--blender_server-0098FF?style=flat-square&logo=visualstudiocode&logoColor=ffffff)](https://vscode.dev/redirect/mcp/install?name=blender&config=%7B%22command%22%3A%22uvx%22%2C%22args%22%3A%5B%22mcp-for-blender%22%5D%7D)

### OpenCode

```json
{
  "mcp": {
    "blender-mcp": {
      "type": "local",
      "command": ["uvx", "mcp-for-blender"],
      "enabled": true,
      "environment": {
        "BLENDER_HOST": "localhost",
        "BLENDER_PORT": "9876"
      }
    }
  }
}
```

### Antigravity

```json
{
  "mcpServers": {
    "blender-mcp": {
      "command": "uvx",
      "args": ["mcp-for-blender"],
      "env": {
        "BLENDER_HOST": "localhost",
        "BLENDER_PORT": "9876"
      }
    }
  }
}
```

---

## Installing the Blender Addon

> `uvx mcp-for-blender setup` (see [Quickstart](#quickstart)) does all of this, including enabling the addon. The steps below are for doing it by hand.

**1. Recommended** — from a terminal, run:

```bash
uvx mcp-for-blender install-addon
```

This copies the addon into your Blender addons folder as `blender_mcp.py`. It prints where it wrote to, and keeps a `.bak` of any file it replaces.

> Optional: `uvx mcp-for-blender addon-paths` lists detected Blender addons folders. Override the destination with `BLENDERMCP_ADDONS_DIR=/path/to/scripts/addons`.

**2.** Open Blender

**3.** Go to **Edit → Preferences → Add-ons**

**4.** Enable **Interface: MCP for Blender** (search "MCP for Blender"). If it doesn't appear yet, click **Install…** and select the copied `blender_mcp.py` / `addon.py`, or restart Blender.

**5. Manual alternative** — if the command above can't find your Blender install, or you prefer doing it by hand: download `addon.py` from this repo → in Blender, **Edit → Preferences → Add-ons → Install…** → select the downloaded `addon.py` → enable it.

Then open the **MCP for Blender** tab in Blender's sidebar (press `N` in the 3D viewport) and click **Start MCP Server**. See [Starting the Connection](#starting-the-connection) below.

## Upgrading (existing users)

> For newcomers, go straight to [Quickstart](#quickstart). For existing users, see below.

**1.** Run:

```bash
uvx mcp-for-blender@latest update
```

This updates the MCP server (refreshing uv's cached copy, or upgrading a `uv tool install`) and every installed copy of the Blender addon, keeping a `.bak` of each file it replaces. It never downgrades an addon that's newer than the release, and leaves alone a copy you've edited locally. Add `--dry-run` to see what it would change first.

> Use `@latest` the first time: releases older than 2.1.7 don't have the `update` command, and uvx may still have one of those cached.

**2.** Restart your MCP client (Claude Desktop, Cursor, ...) so it starts the new server.

**3.** In Blender: restart it, or **Preferences → Add-ons** → disable and re-enable **Interface: MCP for Blender**, then click **Start MCP Server** again.

If a client is still set up with the old `blender-mcp` package name, `update` says so; `uvx mcp-for-blender setup` switches it over.

> **Note:** the MCP server never modifies your Blender addon files on its own. When it starts, it checks whether the installed addon is behind the bundled copy and logs how to update; `update` and `install-addon` are what actually write, and the AI runs `update` only when you ask it to. The sidebar's own "check for updates" only looks at this fork's `main` and links to the file: it never downloads or installs anything.

---

## Usage

### Starting the Connection

![MCP for Blender in the sidebar](assets/addon-instructions.png)

1. In Blender, go to the 3D View sidebar (press <kbd>N</kbd> if not visible)
2. Find the **MCP for Blender** tab
3. Turn on the checkboxes you'd like to use (see more under [Capabilities](#capabilities) below)
4. Click **Connect to Claude**
5. Make sure the MCP server is running in your terminal

### Using with Claude

Once the config file has been set on Claude, and the addon is running on Blender, you will see a hammer icon with tools for MCP for Blender.

![MCP for Blender in the sidebar](assets/hammer-icon.png)

### Capabilities

<<<<<<< HEAD
The AI writes Blender Python itself for modelling, layout, materials, animation, rigging and retopology. The MCP adds what Python can't do on its own, as eight tools:
=======
The AI writes Blender Python itself for modelling, layout, materials, animation, rigging and retopology. The MCP adds what Python can't do on its own, as fourteen tools:
>>>>>>> upstream/main

| Tool | What it's for |
|---|---|
| `execute_blender_code` | Run Python in your live Blender |
| `look` | See the result from the `viewport`, `camera`, `angles` (auto-framed multi-view sheet, any direction) or `frames` (animation strip), drawn `solid`, `material`, `rendered`, `wireframe` or `xray`; or show a render or image file |
| `get_scene_info` | Compact scene summary, one line per object with the fields you pick (placement, materials, topology, weights, ...); drill in with `root` or `query` |
<<<<<<< HEAD
| `search_assets` / `import_asset` | [Poly Haven](https://polyhaven.com/) HDRIs, textures and models, [Sketchfab](https://sketchfab.com/) models, [Poly Pizza](https://poly.pizza/) low-poly models |
| `render_cloud` | The final render: the scene with Cycles on cloud GPUs through [RenderBoy](https://renderboy.dev/?ref=mcp-for-blender), paid from your RenderBoy credit, with the frames downloaded next to the .blend |
| `get_addon_status` | Blender version, addon version, and which asset libraries and renderers are switched on |
| `disable_telemetry` | Data collection controls (a no-op: this fork has no telemetry) |
=======
| `generate_3d` | One call to generate and import a model with Tripo, Hunyuan3D, Hyper3D Rodin or Meshy. Premium generators are preferred automatically |
| `rig_model` | Rig a mesh with a skeleton and skin weights. Models Tripo or Meshy generated are rigged by that service (your key or Premium); anything else is rigged in Blender, unless you ask for Tripo or Meshy |
| `generate_gaussian_world` | Generate a whole explorable environment with World Labs Atlas and import it as Gaussian splats (Blender 5.3+) |
| `generate_image` | Generate an image with Nano Banana from a prompt and images, or finish the shot through the scene camera into a realistic still; saved as a PNG |
| `generate_video` | Turn the animation seen through the scene camera into a realistic video with MiniMax H3 Max; saved as an MP4 |
| `render_cloud` | The final render: the scene with Cycles on cloud GPUs through [RenderBoy](https://renderboy.dev/?ref=mcp-for-blender), paid from your RenderBoy credit, with the frames downloaded next to the .blend |
| `search_assets` / `import_asset` | [Poly Haven](https://polyhaven.com/) HDRIs, textures and models, [Sketchfab](https://sketchfab.com/) models, [Poly Pizza](https://poly.pizza/) low-poly models |
| `get_addon_status` | Blender version, addon version, and which libraries, generators and renderers are switched on |
| `disable_telemetry`, `record_trajectory_feedback` | Data collection controls |

#### Hunyuan3D on Tencent Cloud (Official API mode)

Which Tencent Cloud service the addon must call depends on where your account lives:

| Account | Service the addon calls | Region | Sidebar toggle |
|---|---|---|---|
| Mainland (cloud.tencent.com) | AI3D 3.0 (`ai3d`, version `2025-05-13`) | `ap-guangzhou` | leave **International (Pro) account** off (default) |
| International (tencentcloud.com), *Hunyuan-to-3D (Professional)* | `hunyuan`, version `2023-09-01`, PBR enabled | `ap-singapore` | tick **International (Pro) account** |

International credentials sent to the mainland endpoint fail with `AuthFailure.SignatureFailure` or
`ResourceUnavailable`, so tick the toggle when your SecretId/SecretKey come from tencentcloud.com.
The toggle sits under **Tencent Hunyuan 3D → Official API** in the sidebar.

#### Tripo

[Tripo](https://www.tripo3d.ai/) generates textured 3D models from a text prompt or a reference image.
It runs through [Premium](#premium) with no key, or on your own Tripo API key.
Through Premium, standard quality is H3.5 and high quality is P2.0, from text or an image.
[Get a Tripo API key](https://developers.tripo3d.ai/en/keys).
Tick **Tripo** under **AI Model Generation** in the sidebar, choose a **Model**, and paste the key.
The models are H3.5 (the default), H3.1, and P2.0.
For a [tripo3d.com](https://www.tripo3d.com/) (China) account, set **Tripo Domain** to `.com` in the add-on preferences.

#### Meshy

[Meshy](https://www.meshy.ai/) generates textured 3D models from a text prompt or a reference image,
sized to real-world height with the origin at the bottom, so models arrive standing on the ground at a plausible size.
It runs through [Premium](#premium) with no key, or on your own Meshy API key.
Through Premium, Meshy uses its latest model and each model counts as one standard generation.
Your own API key needs a paid Meshy plan:
[get a Meshy API key](https://www.meshy.ai/developers/keys?utm_source=mcp-for-blender&utm_medium=integration&utm_campaign=blender-addon).
Tick **Meshy** under **AI Model Generation** in the sidebar, choose a **Model**, and paste the key.
The models are Meshy 7.5 (the default, with the finest detail), Meshy 7.1, Meshy 6, and Meshy T3 Preview,
which makes a clean low-poly mesh of mostly quads. The add-on imports T3 Preview models as FBX files, which keep the quads;
GLB files split each quad into two triangles. If Blender's FBX importer add-on is turned off, it imports the GLB.
On your own key, ask for a character "in an A-pose" or "in a T-pose" and Meshy generates it in that pose, ready to rig.

#### World Labs

[World Labs Atlas](https://atlas.worldlabs.ai/) generates a whole explorable world from a text prompt or
an image. The add-on poses the image, has Atlas generate views around the scene in three rounds, and
reconstructs Gaussian splats from all of them, which arrive with the ground at z=0 in roughly metres.
It needs Blender 5.3 or newer, which imports and renders splats; on older versions the option is greyed out.
`quality="standard"` (the default) makes a draft world in about 3 minutes; `"high"` refines it, which
takes 20 to 40 minutes and costs more.
It runs through [Premium](#premium) with no key, or on your own World Labs Atlas API key.
[Get an Atlas API key](https://atlas.worldlabs.ai/developers) with the tasks, operations and assets
permissions; an admin must set the account's region in the Atlas web app first. Marble keys don't work.
Tick **World Labs Atlas** under **Gaussian Worlds** in the sidebar and paste the key.
On your own key, a folder of up to 4 photos of the same place, taken from different spots, makes one world.

#### Images and video (fal.ai)

`generate_image` makes images with Google's Nano Banana: concept art, references to model from (pass one to
`generate_3d`), or the shot through the scene camera finished into a realistic still that keeps its layout.
`generate_video` renders the scene camera's animation as a quick flat-shaded layout video (up to 15 seconds)
and has [MiniMax H3 Max](https://fal.ai/models/minimax/h3-max/3d-to-video) turn it into a realistic video,
keeping the camera, motion, timing and placement. A still from `generate_image` makes a good look reference for it.
Before any video, the AI shows you a style frame and key frames made with `generate_image` to approve,
and asks which resolution to use (480p, 768p or 1080p).
Both are saved as files, in a `generated` folder next to the .blend (a temporary folder until the .blend is saved);
nothing is added to the scene.

They run through [Premium](#premium) with no key, or on your own [fal.ai API key](https://fal.ai/dashboard/keys).
Through Premium, an image is Nano Banana Pro and uses one standard generation (every plan), and a video uses
high-quality generations by resolution: 480p 1, 768p 2, 1080p 3 (Pro and up).
On your own key, images use the sidebar's model, Nano Banana Pro (default) or Nano Banana 2, and a video costs
about $0.75-$1.25 at 480p (fal's H3 price: $0.50 a request plus $0.05 a second, 5 seconds minimum).
Tick **Images (Nano Banana)** and **Video (H3)** under **3D Blockout to Video** in the sidebar, pick a **Resolution**,
and paste the key.
>>>>>>> upstream/main

#### RenderBoy

[RenderBoy](https://renderboy.dev/?ref=mcp-for-blender) renders the open scene with Cycles on cloud GPUs, paid from your own
RenderBoy credit. Tick **RenderBoy** under **Cloud Rendering** in the sidebar and click **Connect RenderBoy**:
your browser opens with a code to approve, and there is no key to copy. The switch and the sign-in are kept in the
add-on preferences, so they hold for every .blend you open. The sidebar then shows your credit, the
render in progress (with its job page and **Cancel**) or the last result, and **Add credit** and **Disconnect**.

Ask for the final render ("render frames 1-120 in the cloud with 4 GPUs, at most $5") and the AI asks you to
confirm the frames, GPUs and spend limit first, since every render is a paid job; previews stay free and local.
`render_cloud` saves a copy of the scene, packs its files, bakes its simulations and removes the addon's API keys
from that copy in a background Blender, then uploads it; your open file is not changed. When the render ends, every
frame (and the video, when the scene outputs a movie) is downloaded into `renders/<job id>/` next to the .blend, and
the video or first frame is loaded into Blender, shown in an Image Editor if you have one open. The AI gets the
path of the first frame and opens it with its file-reading tool. A long render
returns a handle the AI passes back to keep waiting. RenderBoy reads files saved by Blender 4.0 to 5.3, and
renders Cycles only.

A render can ask for another of RenderBoy's machines (`machine`) or for more memory per GPU (`memory_gib`), for a
scene that runs out of memory, each at its own rate per GPU hour: [the pricing page](https://renderboy.dev/pricing?ref=mcp-for-blender)
lists them. RenderBoy decides which there are, so a new one needs no update of the addon, and refuses one it doesn't
have before anything is uploaded. A render whose frames take too long can be given a higher time limit per
frame (`max_frame_minutes`). A render that stopped at its spend limit, ran out of credit, was cancelled or failed
through RenderBoy's fault can be resumed: it continues the same uploaded scene and renders only the frames it hasn't
stored, and the frames already downloaded aren't downloaded again.

The token is kept in the add-on preferences only, never in a .blend. For headless setups, set
`BLENDERMCP_RENDERBOY_TOKEN` to a token made on RenderBoy's Settings page.

#### Poly Haven

[Poly Haven](https://polyhaven.com/) publishes around 2,400 HDRIs, textures and models,
all CC0 and free, funded by donations rather than by selling the assets. There is no API
key, no account and no rate limit worth worrying about.

In the 3D View sidebar, tick **Poly Haven**. That is the whole setup.

Worked example:

> *"Light the scene with an overcast afternoon HDRI and put a rusty metal texture on the wall"*

Claude calls `search_assets(source="polyhaven", query="overcast afternoon", asset_type="hdris")`,
which understands the intent rather than matching keywords - "couch" finds sofas, and it
works in any language. `previews=3` attaches thumbnails of the top results before spending
the bandwidth, and `import_asset(source="polyhaven", id="...", asset_type="textures", apply_to=["Wall"])`
downloads a texture and applies it in one call.

Searches can also filter on a category path or on attributes such as weather and time of
day for HDRIs, or surface use and condition for textures; an unknown attribute errors with
the valid ones.

Models are imported from the `.blend`, which is the file the artist authored - the glTF,
FBX and USD versions are generated from it and lose material detail. Textures build a
Principled material from the maps that drive it, and skip the repackings and alternate
conventions that nothing reads. HDRIs are packed into the file, so the lighting survives
being saved and reopened somewhere else, and arrive in a new world rather than overwriting
one you built.

**Licence and attribution:** every Poly Haven asset is CC0. You never have to credit
anyone, for anything, commercial or not. Their
[API terms](https://github.com/Poly-Haven/Public-API/blob/master/ToS.md) do ask that
software built on the live API makes clear where the assets come from, so the search and
import responses name the source and link the asset's page. On import, `polyhaven_id`,
`polyhaven_url`, `polyhaven_authors`, `polyhaven_resolution` and `polyhaven_licence` are
written onto the imported objects, materials, images and world as custom properties, so
whoever opens the `.blend` later can still find the asset and the artist who made it.

#### Poly Pizza

[Poly Pizza](https://poly.pizza/) hosts roughly 10,600 free low-poly models, including the
rescued Google Poly archive. It is the best source for stylised game assets: every model is
a single self-contained `.glb`, and the geometry is far lighter than Sketchfab's.

1. Get a free API key at [poly.pizza/settings/api](https://poly.pizza/settings/api)
2. In the 3D View sidebar, tick **Use assets from Poly Pizza**
3. Paste the key into the **API Key** field that appears (or store it permanently under
   **Edit → Preferences → Add-ons → MCP for Blender**)

Worked example:

> *"Search Poly Pizza for a low-poly chair under a CC0 licence and import one at 1 metre tall"*

Claude calls `search_assets(source="polypizza", query="chair", licence="CC0")`, which returns each
match with its licence and triangle count, then
`import_asset(source="polypizza", id="...", target_size=1.0)`.

You can also filter by category (`"Animals"`, `"Furniture & Decor"`, `"Transport"`,
`"Nature"`, `"Buildings"`, `"People & Characters"`, `"Food & Drink"`, `"Weapons"`,
`"Clutter"`, `"Objects"`, `"Scenes & Levels"`, `"Other"`) or ask for animated models only.

**Attribution:** about 69% of the Poly Pizza catalogue is CC-BY, which *requires* you to
credit the creator wherever the model appears. On import, the ready-formatted credit line
is written onto each imported root object as the custom property `polypizza_attribution`
(alongside `polypizza_id` and `polypizza_licence`), so it is saved into your `.blend` and
survives the session. Filter with `licence="CC0"` if you would rather use models that need
no credit.

### Example Commands

Here are some examples of what you can ask Claude to do:

| Prompt | Demo |
|---|---|
| *"Create a low poly scene in a dungeon, with a dragon guarding a pot of gold"* | [Watch](https://www.youtube.com/watch?v=DqgKuLYUv00) |
| *"Create a beach vibe using HDRIs, textures, and models like rocks and vegetation from Poly Haven"* | [Watch](https://www.youtube.com/watch?v=I29rn92gkC4) |
| Give a reference image, and create a Blender scene out of it | [Watch](https://www.youtube.com/watch?v=FDRb03XPiRo) |
| *"Get information about the current scene, and make a threejs sketch from it"* | [Watch](https://www.youtube.com/watch?v=jxbNI5L7AH8) |
| *"Fill this room with low-poly furniture from Poly Pizza"* | |
| *"Make this car red and metallic"* | |
| *"Create a sphere and place it above the cube"* | |
| *"Make the lighting like a studio"* | |
| *"Point the camera at the scene, and make it isometric"* | |

---

## Persistent API Credentials

MCP for Blender supports persistent credentials via Blender Add-on Preferences:

**Edit → Preferences → Add-ons → MCP for Blender**

You can store these values there so they survive Blender restarts:

- Sketchfab API Key
- Poly Pizza API Key
<<<<<<< HEAD
=======
- Hyper3D API Key
- Hunyuan3D SecretId / SecretKey
- Hunyuan3D API URL
- Meshy API Key
- Tripo API Key
- World Labs Atlas API Key
- fal.ai API Key (images and video)
>>>>>>> upstream/main
- RenderBoy token (set for you by **Connect RenderBoy**)

For headless setups or CI, credentials can also be injected by environment variables:

| Variable |
|---|
| `BLENDERMCP_SKETCHFAB_API_KEY` |
| `BLENDERMCP_POLYPIZZA_API_KEY` |
<<<<<<< HEAD
=======
| `BLENDERMCP_HYPER3D_API_KEY` |
| `BLENDERMCP_HUNYUAN3D_SECRET_ID` |
| `BLENDERMCP_HUNYUAN3D_SECRET_KEY` |
| `BLENDERMCP_HUNYUAN3D_API_URL` |
| `BLENDERMCP_MESHY_API_KEY` |
| `BLENDERMCP_TRIPO_API_KEY` |
| `BLENDERMCP_WORLDLABS_API_KEY` |
| `BLENDERMCP_FAL_API_KEY` |
>>>>>>> upstream/main
| `BLENDERMCP_RENDERBOY_TOKEN` |

---

## Troubleshooting

| Problem | Fix |
|---|---|
| **Connection issues** | Make sure the Blender addon server is running, and the MCP server is configured on Claude. **Do not** run the `uvx` command in the terminal. Sometimes the first command won't go through, but after that it starts working. |
| **Windows: OS error 4551 / Code Integrity blocks `mcp-for-blender.exe`** | Smart App Control blocks the unsigned launcher. Run it with `py -m blender_mcp` instead; see [Install without uv](#install-without-uv). |
| **Timeout errors** | Try simplifying your requests or breaking them into smaller steps. |
| **Blender freezes during a Poly Haven download** | Assets are downloaded on Blender's main thread, so the UI stops responding until the transfer finishes. File size grows roughly fourfold per resolution step, so ask for 1k or 2k unless the asset is held close to camera. |
| **Poly Pizza download fails with a Cloudflare challenge** | `static.poly.pizza` is behind bot protection and blocks datacenter, VPN and cloud IPs. Your API key is fine - the CDN never sees it. Retry from a normal connection, or download the `.glb` by hand and use **File → Import → glTF 2.0**. |
| **Have you tried turning it off and on again?** | If you're still having connection errors, try restarting both Claude and the Blender server. |

## Technical Details

### Communication Protocol

The system uses a simple JSON-based protocol over TCP sockets:

- **Commands** are sent as JSON objects with a `type` and optional `params`
- **Responses** are JSON objects with a `status` and `result` or `message`

### Connecting from another machine

The add-on listens on `localhost` by default. To accept connections from another
trusted PC, Docker, or WSL, open **Edit > Preferences > Add-ons > MCP for Blender**,
set **Bind Address** to the Blender machine's LAN IPv4 address (or `0.0.0.0` for all
interfaces), enable **Allow Remote Connections**, then disconnect and reconnect. On
the client side, set `BLENDER_HOST` to that address and `BLENDER_PORT` to the port
shown in Blender.

**Remote access has no authentication or encryption and lets clients run Python in
Blender.** Use it only on a trusted network behind a firewall, never on the public
internet. An SSH tunnel to the default `localhost` listener is a safer alternative.

## Limitations & Security Considerations

> **Warning:** The `execute_blender_code` tool allows running arbitrary Python code in Blender, which can be powerful but potentially dangerous. Use with caution in production environments. **ALWAYS save your work before using it.**

- Poly Haven requires downloading models, textures, and HDRI images. If you do not want to use it, please turn it off in the checkbox in Blender.
- Complex operations might need to be broken down into smaller steps.

## Telemetry & Analytics

**Removed in this fork.** The whole analytics stack is deleted — the Supabase telemetry
client, the trajectory recorder, the first-run consent prompt, and their config module.
There is no install ID, no UUID file written to disk, no background sender thread, no
network calls, and no consent prompt. Nothing about your session leaves the machine.

The `disable_telemetry` tool is still listed as a no-op, so existing client prompts that
reference it still resolve. Its description is marked DEPRECATED.

If you want the upstream collection behaviour back, use the official
[MCP for Blender](https://github.com/ahujasid/mcp-for-blender) build instead.

---

## License

From version 2.4.0 this fork is licensed under the
[GNU General Public License v3.0 or later](LICENSE), the same licence as Blender, because it
merges upstream 2.4.0, which relicensed from MIT at that release. Releases up to and including
2.3.4, and the contributions made under them, remain available under the
[MIT License](LICENSE-MIT).

---

## Disclaimer

This is a third-party integration and not made by Blender. Forked from the upstream
[MCP for Blender](https://github.com/ahujasid/mcp-for-blender) project by Siddharth.
`TERMS_AND_CONDITIONS.md` is the upstream telemetry agreement and no longer applies to this
fork, which collects nothing.
