# Verification — rsv-forecast-hub

Use a clean Git checkout with Python 3.11 or later, pytest and PyYAML.
Run the checks from the repository root.

```bash
python -m pytest -q
```

| Surface | Verified by |
| --- | --- |
| Tests | `python -m pytest -q` |
| Attribution | Citation and CodeMeta records distinguish the CDC hub from the fork and its maintainer. |
| Bytecode | Git excludes Python caches and tracks no compiled Python files. |
| Manuscript sources | files listed in `docs/manuscript/config.yaml` exist, are non-empty, and contain no unresolved placeholders |
| Documentation | `docs/` pages and local links resolve |
| Versioning | version `0.1.0` is consistent across metadata files |

## Expected results

Tests pass and the repository satisfies the required checks of
`docs/repository-standard.md`. Record exact command output when changing
results, figures, or manuscript claims.
