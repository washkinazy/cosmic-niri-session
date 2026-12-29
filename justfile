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
    printf 'Writing the Cosmic Niri Session login entry to %s\n' "$entry"
    printf '  The login manager will run %s\n' "$launcher"
    sed "s|@PREFIX@|$prefix|g" cosmic-niri.desktop.in > "$entry"
    printf 'Setting login entry permissions to 0644\n'
    chmod 0644 "$entry"
    printf 'Cosmic Niri Session installation complete.\n'

uninstall rootdir="" prefix="/usr/local":
    rm -f -- "$1${2%/}/share/wayland-sessions/cosmic-niri.desktop" "$1${2%/}/bin/start-cosmic-niri"
