# PLE Competition Documentation & Experiment Log

- **Competition:** Google — Agent Harness on Physical-Engineering's Last Exam (`physical-engineerings-last-exam`)
- **Starter Kit:** `/home/swarna-sekhar-dhar/projects/ple`
- **Harness Repo:** `/home/swarna-sekhar-dhar/projects/my-ple-harness`
- **Primary Model (Baseline):** `google-cloud/gpt-oss-120b` via Vertex AI proxy (`gen-lang-client-0212768379`)
- **Deliverable Media:** `/home/swarna-sekhar-dhar/Downloads/ME/delivarable/21122026/`

## Stage 1: Kit Verification (`2026-12-22`)
- `uv run python -m kit check ../my-ple-harness` -> **PASS**
  - `submission.yaml`: `custom-openai: google-cloud/gpt-oss-120b, egress none`
  - `build`: `plebench-serve:913c88851748b0dd` (`115 MiB`)
  - `model`: `gpt-oss 120B` answered in `23.7 s`
  - `smoke`: `hello.txt` written in `3 s` (`1,197 in / 337 out`)
  - `mcp`: `mcp.txt` written in `5 s` (`2,013 in / 249 out`)

## Stage 2: 2-Task Baseline Evaluation (In Progress)
- Target tasks (`grading: checks`, deterministic):
  1. `data-hall-mep-routing` (Mechanical engineering)
  2. Electrical 13.8 kV conveyance study (`grading: checks`)
- Goal: Establish baseline score, token cost, and failure modes before grafting `plan-verify` (Planner → Solver → Hard-Constraint Verifier).

### Baseline Results (`custom-openai` on `google-cloud/gpt-oss-120b`, run `custom-openai-20261222-004232`)
| Task | Domain | Score | Duration | Tokens (in / out / cache) | Failure Mode |
|---|---|---:|---:|---:|---|
| `data-hall-mep-routing` | Mechanical | `0.000` | `48 s` | `10,780 / 7,442 / 0` | Premature early stop after 2 tool requests; 0 deliverables written |
| `mv-conveyance-study` | Electrical | `0.000` | `17 s` | `9,351 / 831 / 107` | Premature early stop after 0 tool requests; 0 deliverables written |

### Root Cause Diagnosis
1. **No Deliverable-Existence / Early-Stop Guard:** `custom-openai/serve.py` exits as `done` on the first assistant response without tool calls, even when no deliverable files were created in the workspace.
2. **No Planner → Verifier Separation:** `gpt-oss-120b` emitted raw harmony/commentary text without executing the full multi-step engineering workflow.
3. **Next Ablation (`+ plan-verify`):** Graft `plan-verify`'s Planner → Worker → Hard-Constraint Verifier loop + deliverable-existence guard onto `custom-openai`, and benchmark both `gpt-oss-120b` and `gemini-3.8-flash` / `gemini-4-argon` on the same 2 tasks.

### Ablation 1: `+ Plan-Verify (gpt-oss-120b)` (`custom-openai-20261222-010834`)
- `data-hall-mep-routing`: `0.000`, `392 s`, `220,447 in / 86,135 out / 18,377 cache`
- `mv-conveyance-study`: `0.000`, `114 s`, `243,108 in / 18,667 out / 29,308 cache`
- **Diagnosis:** The Verifier correctly caught that `output/solution.py` was still a placeholder stub and `output/submission.zip` was missing. However:
  1. `require_action` counted read-only `bash` (`ls -R`) as an action, letting the Worker exit without writing deliverables.
  2. `gpt-oss-120b` burned tokens reading binary `.xlsx` with `sed` and stopped without writing code or `submission.zip`.
- **Next:** Fix `write_deliverable` guard in `serve.py` (only `write_file` or mutating `bash` clears the guard, and reset `early_nudges` on fix rounds) + run Cross-Model evaluation with `google-cloud/gemini-3.8-flash` (or `gemini-4-argon`).

### Ablation 2: `+ Plan-Verify + Deliverable Guard` (`google-cloud/gemini-3.8-flash`, run `my-ple-harness-20261222-114538`)
- `data-hall-mep-routing`: **`0.000`** (`5,031 s`, `70,651,319 in / 69,035,559 cache (97.7%) / 383,953 out`)
  - **Root Cause (`ERR_CLASH`):** `output/solution.py` executed and produced `model.ifc`, but the grader detected a geometric clash (`ERR_CLASH`) even though the Worker's self-reported JSON claimed `"hard_clashes_count": 0`. Our Verifier trusted the Worker's summary instead of running an independent geometric clash/constraint script on `model.ifc`.
- `mv-conveyance-study`: **`0.204577`** (`4,198 s`, `19,435,656 in / 16,081,262 cache / 315,689 out`)
  - **Result:** `exec_status: "ok", valid: 1` (improved from `0.000` baseline).
- **Mean over 2 tasks:** **`0.102289`** (vs. `0.000` baseline).

### Next Improvement (Ablation 3)
1. **Independent Geometric / Constraint Verification in `VERIFIER_PROMPT`:** Instruct the Verifier to *never* trust self-reported summary metrics — always write/run an independent Python verification check (e.g., 3D bounding-box / `ifcopenshell.geom` clash & clearance check, NEC/code formula recomputation, cost/objective optimization check) in `/tmp/verify_check.py` via `bash`.
2. **Hard-Constraint Objective Optimization (`O'`):** Add an explicit optimization pass in `WORKER` / `VERIFIER` when `G == 1` (`s = 0.4·p + 0.6·G·O'`) to improve `mv-conveyance-study` from `0.205` toward `0.60+`.
