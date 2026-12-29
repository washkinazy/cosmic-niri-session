# Contributing to Cosmic Niri Session

Create a feature branch, choose a pull request title, and prepare the RPM version.

```sh
just prepare-pr 'fix: describe the change'
just check
just rpm /tmp/cosmic-niri-rpm
```

Use `feat:` or `feat(scope):` for a minor release. Other ordinary titles
prepare a patch release. For an explicitly requested major release, use
`release: vX.0.0` as the title, with the next major version. Version preparation
uses `origin/main`, so repeating it against the same base gives the same result.
The first package release starts at 0.1.0.

Open a draft PR against `main`, describe what changed and list the checks you
ran. Merge through GitHub after **RPM validation** and any configured review
requirements pass. If `main` advances, update the branch and run preparation
and validation again. After merge, run `just sync-main`.

## Fedora builds

A validated merge to `main` publishes a GitHub release and submits its tag
to COPR for Fedora 44, Fedora 45, and Rawhide (x86_64). The workflow reads the
complete COPR API configuration from the `COPR_CONFIG` Actions secret.
[Cosmic Niri Session COPR builds](https://copr.fedorainfracloud.org/coprs/washkinazy/cosmic-niri-session/builds/)

To retry a failed submission, dispatch **Build COPR release** on `main` with
the published tag. Check for an existing queued or successful build first.
