# Working on Cosmic Niri Session

`start-cosmic-niri` launches the session and hands Niri's environment to COSMIC.
`cosmic-niri.desktop.in` is the display-manager entry used by both the source
installer and the RPM. Release Please synchronizes `VERSION` and the package spec.

## Branch and review workflow

1. Start each change on a feature branch. Use `codex/` for agent-created branches.
2. Use a Conventional Commit title. Release Please updates the package versions
   in its generated release PR.
3. Run `just check` and `just rpm /tmp/cosmic-niri-rpm`. For changes to the
   session or applet behavior, verify the affected behavior in an isolated
   COSMIC session on Niri and record any validation limits.
4. Open a draft PR against `main` with the change summary and checks. Review
   the diff and mark the PR ready after validation of the current head.
5. Ready owner PRs merge automatically after
   **RPM validation** passes. For a manual merge, use
   `gh pr merge --squash --match-head-commit` with the checked head commit.
6. Run `just sync-main` after merging. Verify the generated release PR,
   release tag, and COPR submission. Check each chroot before reporting
   an RPM as available.

Markdown-only PRs use a lightweight diff check for auto-merge. Skip local build
and test commands for these PRs. Markdown-only pushes to main skip Release
Please and COPR.

## Session and packaging conventions

- Keep the source installer and RPM entry aligned. The RPM installs into
  `/usr/bin` and `/usr/share/wayland-sessions`.
- Keep existing Niri settings, keybindings and other login entries intact.
  Exercise changes to sockets or portal activation using a private test
  session or stub service commands.
- Keep COPR credentials in the `COPR_CONFIG` Actions secret. Package checks run
  on pull requests. COPR submission runs after a validated release from `main`.
- For release commands and retry instructions, see [CONTRIBUTING.md](CONTRIBUTING.md).
