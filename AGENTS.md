# Working on Cosmic Niri Session

`start-cosmic-niri` launches the session and hands Niri's environment to COSMIC.
`cosmic-niri.desktop.in` is the display-manager entry used by both the source
installer and the RPM. The package spec in `packaging/` owns the release version.

## Branch and review workflow

1. Start each change on a feature branch. Use `codex/` for agent-created branches.
2. Choose the PR title and run `just prepare-pr 'PR title'` before testing.
   A `feat:` or `feat(scope):` title advances the minor version. An ordinary
   title advances the patch. Use `release: vX.0.0` for an explicitly requested
   major release. Include the spec version change in the PR.
3. Run `just check` and `just rpm /tmp/cosmic-niri-rpm`. For session changes,
   verify compositor startup and shutdown in an isolated session. Review the
   diff and record checks and any verification limits.
4. Push the branch and open a draft PR targeting `main`. Summarize the change
   and checks there. Keep review handoffs in chat.
5. Mark the PR ready after review. Merge through GitHub only when **RPM
   validation** and any required reviews pass for the current head. Use
   `gh pr merge --match-head-commit` when merging with the CLI. If `main`
   advances, update the branch, prepare the version again and rerun validation.
6. After merge, run `just sync-main`. The validated commit publishes its
   version tag and GitHub release, then submits that tag to COPR. Check all
   configured chroots before reporting a release as available.

## Session and packaging conventions

- Keep the source installer and RPM entry aligned. The RPM installs into
  `/usr/bin` and `/usr/share/wayland-sessions`.
- Keep existing Niri settings, keybindings and other login entries intact.
  Exercise changes to sockets or portal activation using a private test
  session or stub service commands.
- Keep COPR credentials in the `COPR_CONFIG` Actions secret. Package checks run
  on pull requests. COPR submission runs after a validated release from `main`.
- For release commands and retry instructions, see [CONTRIBUTING.md](CONTRIBUTING.md).
