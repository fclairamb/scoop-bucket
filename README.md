# scoop-bucket

Scoop bucket for [SolidPing](https://solidping.io), self-hostable uptime monitoring.

```powershell
scoop bucket add fclairamb https://github.com/fclairamb/scoop-bucket
scoop install solidping          # the server (solidping.exe)
scoop install solidping-client   # only the CLI (sp.exe)
```

| Package | Binary | Contents |
|---|---|---|
| `solidping` | `solidping.exe` | The SolidPing server, with its embedded dashboard |
| `solidping-client` | `sp.exe` | SolidPing CLI: manage and monitor SolidPing instances |

In PowerShell, `sp` is a built-in alias of `Set-ItemProperty`: call the CLI as `sp.exe` there (`sp.exe --help`).

A daily workflow bumps both manifests to the latest [solidping release](https://github.com/fclairamb/solidping/releases/latest).
