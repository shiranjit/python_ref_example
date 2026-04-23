# Python Reference Project

Personal Python 3.13 workspace for coding challenges, algorithms, data structures, and optimization problems.

## Branch Strategy

```
main          ← production (stable, merged from release only)
release       ← testing/staging (merged from development)
development   ← active development (merged from feature branches)
feature/*     ← one branch per problem/task
```

All work happens in a `feature/` branch. Merge path: `feature/*` → `development` → `release` → `main`.

**Branch naming:** `feature/<category>-<problem-name>`
Examples: `feature/algo-two-sum`, `feature/ds-lru-cache`, `feature/opt-fibonacci`

## Structure

```
algorithms/       # sorting, searching, graph, dynamic programming, etc.
data_structures/  # trees, heaps, tries, graphs, etc.
optimization/     # performance-focused problems and benchmarks
challenges/       # LeetCode, HackerRank, and general puzzles
_template/        # copy these when starting a new problem
```

## Setup

```bash
# Activate the virtual environment
source venv/bin/activate

# Install dependencies (first time only)
pip install pytest ruff

# Install the pre-commit hook (runs ruff + pytest before every commit)
make install-hooks
```

## TDD Workflow (Red → Green → Refactor)

Every problem follows strict TDD. Never write implementation before tests.

```bash
# 1. Start a feature branch from development
git checkout -b feature/algo-two-sum development

# 2. Copy templates
cp _template/problem_template.py algorithms/two_sum.py
cp _template/test_template.py algorithms/test_two_sum.py

# 3. Fix the import in the test file
#    from algorithms.two_sum import solve

# 4. RED — fill in test cases, run pytest — tests must FAIL
make test

# 5. GREEN — implement solve() until all tests pass
make test

# 6. REFACTOR — clean up code, keep tests green
make check   # runs lint + tests together

# 7. Commit and merge back to development
git add algorithms/two_sum.py algorithms/test_two_sum.py
git commit -m "add two-sum solution"
git checkout development
git merge --no-ff feature/algo-two-sum
git push origin development
```

## Merging Between Branches

```bash
# development → release (ready for testing)
git checkout release
git merge --no-ff development
git push origin release

# release → main (ready for production)
git checkout main
git merge --no-ff release
git push origin main
```

## Common Commands

```bash
make test          # run all tests
make lint          # ruff check
make format        # ruff format
make check         # lint + tests
make install-hooks # wire pre-commit hook

# Run a single problem's tests
venv/bin/pytest algorithms/test_two_sum.py

# Run a problem directly
python algorithms/two_sum.py
```
