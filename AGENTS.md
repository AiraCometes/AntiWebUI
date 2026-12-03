# Agent instructions

This repository is a soft fork of `bea4dev/AntiWebUI`, growing into an independent native Rust GUI framework. It holds code, tests, and the configuration that builds and checks them. Planning documents (requirements, decisions, research) live outside this repository; work arrives here as an approved GitHub issue that states what to build.

## Ownership of files

- Upstream-owned: `src/`, `docs/design/`, `README.md`, `Cargo.toml`, `Cargo.lock`, `image/`, licence files. Keep edits to them small, and list them in the PR description.
- Fork-owned: `AGENTS.md`, `CLAUDE.md`, `mise.toml`, `hk.pkl`, `.rumdl.toml`, `.taplo.toml`, `rust-toolchain.toml`, `benchmarks/`, and future fork directories.

## Writing

Everything in the repository is English: comments, rustdoc, commits, issues, PRs. Conversation with the maintainer may be Japanese.

## Checks

- `mise run check` runs every fast check on fork-owned files. The hk pre-commit hook runs the same checks on staged files.
- After `mise.toml` changes, run `mise install` on the host. Tools installed only inside an agent sandbox are not visible to hooks that run outside it.

## Upstream

Bring upstream in with merge commits from `upstream/main`. A pull request to `bea4dev/AntiWebUI` is sent only after the maintainer approves it.

Name the fork whenever you open a pull request: `gh pr create --repo AiraCometes/AntiWebUI --base main`. On a fork, `gh` and PR tools default to the parent repository, which opens the PR upstream.
