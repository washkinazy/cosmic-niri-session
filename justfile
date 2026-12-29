set positional-arguments
set shell := ["bash", "-eu", "-o", "pipefail", "-c"]

check:
    python3 -c 'from pathlib import Path; p = Path("start-cosmic-niri"); compile(p.read_bytes(), str(p), "exec")'
    directory=$(mktemp -d); trap 'rm -rf -- "$directory"' EXIT; sed 's|@PREFIX@|/usr|g' cosmic-niri.desktop.in > "$directory/cosmic-niri.desktop"; desktop-file-validate "$directory/cosmic-niri.desktop"

install rootdir="" prefix="/usr/local":
    #!/usr/bin/env bash
    set -euo pipefail
    rootdir=$1
    prefix=${2%/}
    if [[ ! $prefix =~ ^(/[a-zA-Z0-9._+-]+)+$ ]]; then
        echo "prefix must be an absolute path such as /usr or /usr/local" >&2
        exit 1
    fi
    launcher="$prefix/bin/start-cosmic-niri"
    sessions="$rootdir$prefix/share/wayland-sessions"
    entry="$sessions/cosmic-niri.desktop"

    printf 'Installing launcher at %s (mode 0755)\n' "$rootdir$launcher"
    install -Dm0755 start-cosmic-niri "$rootdir$launcher"
    printf 'Ensuring the Wayland session directory exists at %s\n' "$sessions"
    install -d "$sessions"
    printf 'Writing the "COSMIC: Niri Session" login entry to %s\n' "$entry"
    printf '  The login manager will run %s\n' "$launcher"
    sed "s|@PREFIX@|$prefix|g" cosmic-niri.desktop.in > "$entry"
    printf 'Setting login entry permissions to 0644\n'
    chmod 0644 "$entry"
    printf 'Cosmic Niri Session installation complete.\n'

uninstall rootdir="" prefix="/usr/local":
    rm -f -- "$1${2%/}/share/wayland-sessions/cosmic-niri.desktop" "$1${2%/}/bin/start-cosmic-niri"

# Prepare the package version for the pull request title.
prepare-pr title:
    git fetch origin main
    python3 scripts/version.py prepare --base=origin/main --title="$1"

# Fast-forward local main and fetch release tags.
sync-main:
    git switch main
    git pull --ff-only --tags origin main

# Build source and binary RPMs from the files in this checkout.
rpm output:
    #!/usr/bin/env bash
    set -euo pipefail
    topdir=$(realpath -m -- "$1")
    version=$(python3 scripts/version.py check)
    archive="cosmic-niri-session-$version"
    mkdir -p "$topdir/SOURCES" "$topdir/tmp"
    tar --transform="s|^|$archive/|" -czf "$topdir/SOURCES/$archive.tar.gz" \
        LICENSE README.md start-cosmic-niri cosmic-niri.desktop.in
    rpmbuild -ba --define "_topdir $topdir" --define "_tmppath $topdir/tmp" packaging/cosmic-niri-session.spec
