set quiet

# manualy update this
YEAR := "2026"

_default:
  just --list

# run linting and typecheking over the solutions
lint:
  uv run -- ruff check --quiet
  uv run -- ruff format --check --quiet
  uv run -- ty check --quiet

# run every solution for a given year
validate year:
	for i in $(seq 1 25); do ./advent $i --slow --year {{year}}; echo; done;

# run the dev server for the blog
dev:
  just --justfile blog/justfile dev

# add all and commit with message "{{year}} day {{day}}"
commit day year=YEAR: lint
  gg "{{year}} day {{day}}"

# open all the relevant files for a given day. Hardcodes the current year.
open day:
  code -r solutions/{{YEAR}}/day_$(printf %02d {{day}})/solution.py solutions/{{YEAR}}/day_$(printf %02d {{day}})/input.t* solutions/{{YEAR}}/day_$(printf %02d {{day}})/solution.md

start *args:
  ./start {{ args }}

format *args:
  uv run -- ruff format {{ args }}

lint-fix *args:
  uv run -- ruff check --fix {{ args }}
