# Monorepo layout

This is a **pnpm workspace** monorepo. Recipes are organized **by product → language →
recipe**:

```
recipes/<product>/<language>/native/<recipe-name>/
```

```
speechify-cookbook/
├── AGENTS.md                  # entry point → points into agents/
├── agents/                    # modular, load-on-demand instructions
├── README.md                  # human-facing index of every recipe
├── COVERAGE.md                # product × language matrix
├── CONTRIBUTING.md
├── package.json               # workspace root (prettier, shared scripts)
├── pnpm-workspace.yaml        # workspace globs + dependency catalog
├── tsconfig.base.json         # shared TS compiler options
├── templates/                 # copy-to-start scaffolds
│   ├── typescript/recipe/
│   └── python/recipe/
└── recipes/
    └── audio/                 # Text-to-Speech today; will expand
        ├── typescript/native/<recipe>/   # fetch
        ├── python/native/<recipe>/       # requests
        └── bash/native/<recipe>/         # curl + jq
```

## Why this shape

- **Product first** reads naturally for a product-led company — a user lands on "audio"
  then picks their language.
- **`native/`** is left from when each recipe also had an SDK version. Docs and posts link
  to these paths, so it stays. `sdk/README.md` points old links here.
- **Self-contained recipes**: each leaf folder has its own manifest, `.env.example`, and
  `README.md` so it can be copied out and run alone.

## Products

| Folder   | What                                        | Status                               |
| -------- | ------------------------------------------- | ------------------------------------ |
| `audio/` | Text-to-Speech, plus future audio products. | Active. TypeScript, Python and Bash. |

## Languages and tooling

| Language      | Manager  | Workspace member?                           | Notes                                                                       |
| ------------- | -------- | ------------------------------------------- | --------------------------------------------------------------------------- |
| TypeScript/JS | **pnpm** | Yes — matched by `recipes/*/typescript/*/*` | Run with `tsx`. Versions come from the `catalog:` in `pnpm-workspace.yaml`. |
| Python        | **uv**   | No (managed per-recipe)                     | Each recipe has its own `pyproject.toml`; run with `uv run`.                |
| Bash          | —        | No (curl scripts)                           | Each recipe is a `.sh` (curl + jq) you can copy-paste. `chmod +x`.          |

## Naming rules

- Folders are **kebab-case**: `audio`, `streaming-to-file`.
- Language folders are exactly `typescript`, `python`, or `bash`.
- Recipe names describe the task, not the API method: `quickstart`, `streaming-to-file`,
  `clone-a-voice`, `phone-call-agent`.
- Empty leaf folders (a language with no recipes yet) carry a `.gitkeep` so the namespace
  stays visible.

## Workspace mechanics

- `pnpm install` at the root installs all TypeScript recipes.
- Shared dependency versions live in the **catalog** (`pnpm-workspace.yaml`). Recipes
  reference them as `"dotenv": "catalog:"`.
- `pnpm -r <script>` runs a script across every JS recipe; `pnpm --filter <name> <script>`
  targets one.
- Python recipes are intentionally **outside** the pnpm workspace — see
  [`python-recipes.md`](./python-recipes.md).
