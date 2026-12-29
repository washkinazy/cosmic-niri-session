# Contributing to Cosmic Niri Session

Create a feature branch and use a Conventional Commit title. Validate the
change with `just check` and `just rpm /tmp/cosmic-niri-rpm`, then open a draft
PR against `main`. Mark it ready after reviewing the checks for the current
head. Ready owner PRs merge automatically once RPM validation passes.

Release Please opens a separate PR that updates the changelog and package
versions. GitHub auto-merges that PR after validation. When GitHub publishes
the tag, the release workflow submits it to the shared COPR project.
The release and merge jobs use the `RELEASE_PLEASE_TOKEN` Actions secret.

After merging, run `just sync-main`.

## Fedora builds

Merging the generated release PR publishes a GitHub release and submits its tag
to COPR for Fedora 44, Fedora 45, and Rawhide (x86_64). The workflow reads the
complete COPR API configuration from the `COPR_CONFIG` Actions secret.
[Cosmic Niri Session COPR builds](https://copr.fedorainfracloud.org/coprs/washkinazy/cosmic-niri-session/builds/)

To retry a failed submission, dispatch **Build COPR release** on `main` with
the published tag. Check for an existing queued or successful build first.
