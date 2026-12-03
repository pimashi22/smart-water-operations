# Security and GitHub Readiness Review

**Review date:** 2026-12-01  
**Scope:** Read-only audit of the Smart Water Management workspace. No application fixes were made during the audit. Secret values are intentionally omitted.

## Findings

| # | Severity | Location | Finding and recommended action |
|---|---|---|---|
| 1 | High (not present in follow-up) | `router-agent/main.py`; `router-agent/logic.py`; `router-agent/index.html`; `router-agent/tests/test_auth.py` | Follow-up verification on 2026-12-03 did not find the reported browser-cookie exposure in the current source. Dashboard access uses separate HTTP Basic credentials, while the shared internal service key remains server-side for service-to-service requests; the dashboard test checks that no cookie is set. No source change was indicated. |
| 2 | High (not present in follow-up) | `router-agent/main.py`; `collector-agent/main.py`; `alert-agent/main.py`; `summarizer-agent/main.py`; `router-agent/.env.example`; `collector-agent/.env.example`; `ir-module/.env.example` | Follow-up verification on 2026-12-03 did not find demo-key fallbacks in the four named agents. Their startup configuration requires a key and rejects missing or placeholder values; the listed example files contain placeholders only. No source change was indicated. |
| 3 | High | `router-agent/.env:8`; `ir-module/.env:6-7` | Local environment files contain populated credentials. Do not commit these files. Rotate the credentials if they were previously committed, copied into a distributable archive, or shared. The values are not reproduced here. |
| 4 | Medium | `iwra/analysis-agent/main.py:27-29,60-102,129`; `iwra/analysis-agent/logic.py:94-114,156-173`; deployment instructions in `router-agent/README.md:55-56` | The Analysis request endpoint lacks authentication. Forecast input can supply a reservoir percentage that affects later forecasts. Require service authentication, validate zone and finite/ranged numeric inputs, and bind the service to a private interface. |
| 5 | Medium | `router-agent/main.py:65-69,152-172`; `summarizer-agent/main.py:38-43`; `summarizer-agent/logic.py:122,155,191` | Caller-controlled zone text is passed into the summarizer prompt. Restrict zones to canonical values before forwarding and keep untrusted text out of prompt instructions. |
| 6 | Medium | `router-agent/.env:8`; `ir-module/.env:6-7`; `ir-module/main.py:86-98` | Router and IR configure different shared keys, while Router sends its own key to IR. This causes routed IR requests to fail authentication. Use one shared configured key, or explicitly configure and forward an IR-specific key. Values are omitted. |
| 7 | Low | `make_friend_zip.py:10-25` | ZIP creation excludes files named exactly `.env`, but may include other private environment variants such as `.env.local`. Use an allowlist or exclude `.env.*` except sanitized examples. No such additional environment file was found during this audit. |

### Example configuration guard

Replace demo fallback assignments with a startup guard. Apply the same policy consistently across services; do not copy an actual key into source:

```python
INTERNAL_API_KEY = os.getenv("INTERNAL_API_KEY", "").strip()
if not INTERNAL_API_KEY or INTERNAL_API_KEY.lower().startswith("change-me"):
    raise RuntimeError("INTERNAL_API_KEY must be configured with a non-placeholder value")
```

IR should also reject its known demo key instead of only logging a warning.

### Analysis endpoint authentication pattern

After loading and validating the configured key as above, protect the endpoint with a dependency. Keep the key server-side; do not expose it to browser JavaScript or cookies:

```python
import hmac
from fastapi import Depends, Header, HTTPException

def require_api_key(x_api_key: str = Header(default="")) -> None:
    if not hmac.compare_digest(x_api_key, INTERNAL_API_KEY):
        raise HTTPException(status_code=401, detail="Unauthorized")

@app.post("/analysis/process", dependencies=[Depends(require_api_key)])
def process(data: dict):
    # Keep the existing request validation and response logic here.
    ...
```

Adapt the signature to the existing endpoint and apply equivalent checks to every route that changes analysis state.

## Environment and examples

- Router, Collector, Alert, and Summarizer read the shared Router `.env`; IR loads its local `.env` first, then the Router `.env`. Existing local IR configuration takes precedence, explaining the current key mismatch.
- The Router `.env.example` contains a demo credential rather than a safe unusable placeholder. The Collector and IR examples contain placeholder values; confirm they cannot be mistaken for production-ready credentials.
- Environment variable names such as `INTERNAL_API_KEY`, `IR_API_KEY`, and `ROUTER_API_KEY` are configuration names, not credentials by themselves.
- Internal API credentials should be required at startup. Do not use a predictable fallback when an environment variable is absent.
- Local `.env` values were not included in this report.

## GitHub readiness

- The root `.gitignore` is present in the current worktree but untracked. The attached ignore-file snapshot is read-only and does not by itself ensure ignore rules are part of the repository. Verify the actual root file and include it before adding project files.
- The current Git branch has no commits; project contents are untracked. Stage only the intended files for each commit.
- No files larger than 50 MB were found. There are Python cache directories, pytest/benchmark caches, and runtime logs; ensure they remain ignored.
- The `collector-agent/data/` and `iwra/data/raw/` CSVs are byte-identical duplicates. Prefer a single canonical copy if the application/pipeline can share it.
- CSV provenance and redistribution rights are unknown. The EDA notebook refers to obtaining a Kaggle CSV but identifies no dataset or URL. Project notes describe readings as simulated/replayed. Confirm source and license before publishing.
- The IR corpus README says the corpus contains assignment samples and that seven documents are illustrative, not real utility policies. Preserve that qualification.
- `iwra/model/model.pkl` is a generated pickle-based artifact loaded by the analysis service. Only load a model generated from a trusted source; decide whether to commit it or document reproducible generation. Processed CSVs and evaluation outputs are also generated and need an explicit tracking decision.
- `Project_Run_Instructions.docx` has author metadata. Review and remove metadata if it identifies a person before distribution.
- Development instructions show services bound to `0.0.0.0` with reload enabled. Mark those as local development only; deployment should use private networking, HTTPS at the boundary, and appropriate access controls.
- The project has no identified top-level README, LICENSE, SECURITY policy, or CI workflow. Add appropriate project documentation and verify dataset/model rights before release.

## Prioritized pre-commit actions

1. Remove the shared key from the dashboard cookie and stop accepting it as browser-session authentication.
2. Remove all demo/fallback credentials; enforce strong configured keys at startup and rotate any credential previously exposed.
3. Add authentication and input validation to the Analysis endpoint; restrict service network exposure.
4. Validate zones before they reach the Summarizer prompt.
5. Align Router/IR key configuration and verify authenticated IR calls.
6. Verify and commit the root `.gitignore`; confirm `.env` files, logs, caches, and generated database files are excluded.
7. Review the ZIP script for environment-file leakage; confirm dataset/model provenance, licensing, and DOCX metadata.
8. Selectively stage intended source/data files, then run tests and a secret scan before the first project commit.
