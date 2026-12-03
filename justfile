ai_review_ci_schema_version := "1"
ai_review_ci_profile := "python"
ai_review_ci_ref := "main"
ai_review_ci_release_channel := "main"
ai_review_ci_workflow_template_version := "1"
ai_review_ci_local_delegation := "global-justfile"
ai_review_ci_default_branch := "main"

[doc("List available recipes")]
[private]
default:
    @just --list

[doc("Validate every card against the schema and the registries")]
[private]
check:
    uv run qualc check

[doc("Validate the YAML and schema of every changed card staged in the Git index")]
[private]
check-staged:
    @uv run --project {{quote(justfile_directory())}} python -m qualc.authoring check-staged

[doc("Resolve a card ID or path to its current editable corpus path")]
[private]
path-card card:
    @uv run --project {{quote(justfile_directory())}} python -m qualc.authoring path {{quote(card)}}

[doc("Parse one card by ID or path (no cross-card or mathematical review)")]
[private]
check-card card:
    @uv run --project {{quote(justfile_directory())}} python -m qualc.authoring check {{quote(card)}}

[doc("List authored collection appearances in source order, optionally in one section")]
[private]
list-cards collection section="":
    @uv run --project {{quote(justfile_directory())}} python -m qualc.authoring list {{quote(collection)}} {{quote(section)}}

[doc("List collection appearances without solution sections, in authored source order")]
[private]
unsolved-in collection section="":
    @uv run --project {{quote(justfile_directory())}} python -m qualc.authoring unsolved {{quote(collection)}} {{quote(section)}}

[doc("Read a card by ID or path, with its recorded appearances and source resources")]
[private]
read-card card:
    @uv run --project {{quote(justfile_directory())}} python -m qualc.authoring read {{quote(card)}}

[doc("Inspect one card's changes against its last commit, including staged edits")]
[private]
diff-card card:
    @uv run --project {{quote(justfile_directory())}} python -m qualc.authoring diff {{quote(card)}}

[doc("Validate one reviewed card's YAML and schema, then commit only that card by the sanctioned hook-free route, keeping other staged work")]
[private]
commit-card card message:
    @uv run --project {{quote(justfile_directory())}} python -m qualc.authoring commit {{quote(card)}} {{quote(message)}}

[doc("Report wiki filesystem measurements as candidates to read (not a gate)")]
[private]
doctor *args:
    uv run python tools/wiki_doctor.py {{ args }}

[doc("List collections with empty provenance, unresolved hrefs, shared hrefs, markdown hrefs, image hrefs, forbidden hrefs, and collection areas with no problem cards (not a gate)")]
[private]
provenance *args:
    uv run python -m qualc.provenance_hrefs {{ args }}

[doc("Compile the corpus: catalog.sqlite + QMD and static HTML projections")]
[private]
build:
    uv run qualc build

[doc("Build and render the site to build/quarto/_site")]
[private]
site: build

[doc("Report pages the home page cannot reach, and links to pages that are not there")]
[private]
crawl: build
    uv run python tools/crawl.py

[doc("Build the current working tree and publish it to the one canonical local preview URL")]
[private]
preview: build
    @uv run python tools/preview.py

[doc("Prove the architectural invariants hold")]
[private]
test:
    .venv/bin/python -m pytest -q -n auto --dist loadfile

[doc("Prepare locked Python test dependencies explicitly.")]
[private]
test-prepare:
    uv sync --frozen --group dev
    uv run --frozen playwright install --only-shell chromium

[doc("Run one test file or exact pytest node suffix serially, with bounded retained evidence.")]
test-file file case="":
    @ai-test-focus --runner pytest --file {{quote(file)}} {{if case == "" { "" } else { "--case " + quote(case) }}}

[doc('Query the catalog directly (e.g. just query "select id, title from cards limit 5")')]
[private]
query sql: build
    @sqlite3 -box build/catalog.sqlite {{ quote(sql) }}

[doc("Lint prose for handwaving and weak reasoning (pass files, or defaults to corpus)")]
[private]
vale *args:
    vale --config .vale.ini {{ if args == '' { 'corpus/problems/**/*.md corpus/collections/**/*.md' } else { args } }}

[doc("Report problem/exercise cards missing metadata (title, areas, topics, body)")]
[private]
complete *args:
    uv run python -m qualc.card_completeness {{ args }}

[doc("Regenerate corpus measurements in CI")]
[private]
backlog:
    uv run python tools/backlog.py

[doc("Sample up to n unsolved card IDs and show their appearances in source order")]
[private]
sample-unsolved collection n="5" section="":
    @uv run --project {{quote(justfile_directory())}} python -m qualc.authoring sample {{quote(collection)}} {{quote(n)}} {{quote(section)}}

[doc("Refresh the MathJax macro set from the author's pandoc preamble")]
[private]
macros:
    uv run python tools/sync_macros.py

[doc("Refresh the command set the site's MathJax build defines (checked against authored mathematics)")]
[private]
mathjax-commands:
    bun tools/mathjax_commands.mjs

[doc("Rewrite the unsolved-cards queue from the corpus")]
[private]
unsolved:
    uv run python tools/unsolved_queue.py

[doc("Rewrite the prose-only-solutions queue from the corpus (solution has no numbered step)")]
[private]
prose-only:
    uv run python tools/prose_queue.py

[doc("Extract a PDF to Markdown with Mistral OCR, writing <markdown>.provenance.json beside it")]
[private]
ocr-pdf pdf markdown:
    bash -c 'source "$HOME/.envrc" && exec uv run --script tools/mistral_ocr.py "$1" "$2"' _ {{quote(pdf)}} {{quote(markdown)}}

[doc("Report problem cards whose statements still contain Unicode mathematics outside LaTeX")]
[private]
extraction-detector:
    uv run python tools/extraction_detector.py

[private]
[doc("Refuse a push whose cards introduce or increase raw extraction mathematics")]
_extraction-detector-push:
    .venv/bin/python tools/extraction_detector.py --range-gate "$(git merge-base HEAD @{upstream})"

[private]
[doc("Check that the committed macro mirror matches a fresh read of pandoc-config")]
_macros-push:
    .venv/bin/python tools/sync_macros.py --check

[private]
[doc("Generate downloadable measurements from the CI checkout")]
_reports-ci:
    uv run python tools/backlog.py --with-queues

[private]
[doc("Fail if any worktree exists (QUAL-09: one checkout, one branch)")]
_no-worktrees:
    #!/usr/bin/env bash
    set -euo pipefail
    extra=$(git worktree list --porcelain | grep -c '^worktree ' || true)
    if [ "$extra" -gt 1 ]; then
        echo "QUAL-09: $((extra - 1)) worktree(s) exist. Streams work directly on main in this clone." >&2
        git worktree list | tail -n +2 >&2
        echo "Land the work on main, then: git worktree remove <path> && git worktree prune" >&2
        exit 1
    fi

[private]
[doc("Reject a commit whose only content is a queue tick or a bare collection index change")]
_no-bare-disposition:
    #!/usr/bin/env bash
    set -euo pipefail
    staged=$(git diff --cached --name-only)
    [ -z "$staged" ] && exit 0
    outside=$(printf '%s\n' "$staged" | grep -vE '^queues/|(^|/)index\.md$' || true)
    [ -n "$outside" ] && exit 0
    author=$(git config user.email)
    case "$author" in
        *users.noreply.github.com) exit 0 ;;
    esac
    echo "Refusing a commit that changes only queue files and collection indexes." >&2
    echo "" >&2
    echo "AGENTS.md, 'Sources and gaps': what the corpus lacks is added in an ordinary commit of the" >&2
    echo "cards themselves, so a reconciliation note or queue tick rides in the commit carrying the" >&2
    echo "cards it describes. Stage the card work alongside it, or leave the queue edit uncommitted" >&2
    echo "until the cards it describes land." >&2
    exit 1

[doc("Run immediate commit-tier quality checks")]
[private]
test-commit: _no-worktrees _no-bare-disposition
    @ai-review-ci local-check --scope staged
    @uv run --no-sync python -m qualc.authoring check-staged

[doc("Check outgoing syntax, changed card data, extraction residue, and the macro mirror without a test campaign.")]
[private]
test-push:
    @ai-review-ci local-check --scope push
    @uv run --no-sync python -m qualc.authoring check-changes --mode push </dev/null
    @just _extraction-detector-push _macros-push

[doc("Read the duration records of past runs and of past `qualc` runs")]
[private]
timings *args:
    uv run python -m qualc.runrecord {{ args }}

[doc("Run the CI acceptance gate and hand this run's duration record to the QC artifact")]
[private]
test-ci:
    #!/usr/bin/env bash
    set -euo pipefail
    records="$(uv run --frozen python -m qualc.runrecord --dir)"
    before="$(ls -1 "$records" 2>/dev/null || true)"
    status=0
    PYTEST_ADDOPTS="-n auto --dist loadfile" just -f ~/ai-review-ci/justfiles/python.just -d . test-ci || status=$?
    after="$(ls -1 "$records" 2>/dev/null || true)"
    fresh="$(comm -13 <(printf '%s\n' "$before" | sort) <(printf '%s\n' "$after" | sort) | sed '/^$/d')"
    if [[ -n "$fresh" ]]; then
        mkdir -p .qc-triage/run-records
        while IFS= read -r name; do cp "$records/$name" .qc-triage/run-records/; done <<< "$fresh"
    fi
    exit "$status"

[private]
[doc("Provision the mathematical document toolchain used by the hosted test suite")]
_ci-setup:
    #!/usr/bin/env bash
    set -euo pipefail
    sudo apt-get update
    sudo apt-get install -y pdf2svg
    uv run --frozen --group dev playwright install --with-deps --only-shell chromium
    if [[ ! -x "$HOME/texlive/bin/x86_64-linux/lualatex" ]]; then
        curl -sSL https://mirror.ctan.org/systems/texlive/tlnet/install-tl-unx.tar.gz | tar -xz -C "$RUNNER_TEMP"
        "$RUNNER_TEMP"/install-tl-*/install-tl --profile ci/texlive.profile --texdir "$HOME/texlive"
    fi
    echo "$HOME/texlive/bin/x86_64-linux" >> "$GITHUB_PATH"
    git clone --depth 1 https://github.com/dzackgarza/pandoc-config.git "$HOME/.pandoc"

[doc("Run the scheduled whole-tree audit (semgrep and debt scans) through the central implementation")]
[private]
ambient:
    @just -f ~/ai-review-ci/justfiles/python.just -d . ambient

[doc("Install or refresh the OpenMath OS worker tools.")]
[private]
setup-openmath-os:
    #!/usr/bin/env bash
    set -euo pipefail
    if [[ ! -e "$HOME/ai/.git" ]]; then
        git clone --depth 1 --single-branch --branch main https://github.com/dzackgarza/ai.git "$HOME/ai"
    else
        git -C "$HOME/ai" pull --ff-only
    fi
    REPO="$HOME/ai" just -f "$HOME/ai/justfile" setup-openmath-os
