# Contributing / release

## Package

```powershell
npx @vscode/vsce package --no-dependencies
```

## Publish to Open VSX

Token from https://open-vsx.org/user-settings/tokens — do not commit it.

```powershell
$env:OVSX_PAT = "ovsxat_..."
npx ovsx publish forge-dark-1.0.0.vsix -p $env:OVSX_PAT
```

Bump `package.json` version before republishing.
