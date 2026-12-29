# Cosmic Niri Session

Adds a **Cosmic Niri Session** login option. Niri manages windows, workspaces, and keybindings. COSMIC starts and manages its desktop components through `cosmic-session`.

## Requirements

- COSMIC desktop with the modern `cosmic-session` compositor IPC. This module targets `cosmic-session` 1.12 and its environment-only IPC.
- Niri with support for a startup command after `--` (26.04 verified).
- Python 3.9 or newer, a session D-Bus, and `dbus-update-activation-environment` for D-Bus and systemd activation. The launcher uses `dbus-run-session` if it can't find a session bus.
- `just` for installation and `desktop-file-validate` for `just check`.

Drakulix's demo used an IPC bridge that also forwarded privileged Wayland connections. The current COSMIC IPC only needs an environment message. This module launches Niri as the compositor child of `cosmic-session` and uses Niri's command-line startup hook to collect `WAYLAND_DISPLAY`, `NIRI_SOCKET`, and optional `DISPLAY`. It updates the activation environment before notifying COSMIC that Niri is ready. [Original demo](https://github.com/Drakulix/cosmic-ext-extra-sessions/blob/main/HowThisWorks.md) · [Current compositor IPC](https://github.com/pop-os/cosmic-comp/blob/master/cosmic-comp-ipc/src/lib.rs)

On systemd, the launcher stops desktop portal services left running by a previous login after publishing the new display environment. D-Bus can then start them on the new display using your existing Niri portal preferences.

## Install and log in

Run from this directory.

```sh
just check
sudo just install
```

Log out and choose **Cosmic Niri Session** from the display manager's session menu. The default install uses `/usr/local/bin` and `/usr/local/share/wayland-sessions`. The old **COSMIC on niri** entry from `cosmic-ext-extra-sessions` uses a separate file, typically `/usr/local/share/wayland-sessions/cosmic-ext-niri.desktop`.

For packaging, `just install /tmp/stage /usr` stages both files with the final executable path in the session entry. To update a previous install in `/usr`, run `sudo just install "" /usr`.

## Niri configuration

Niri reads its usual config, including the `NIRI_CONFIG` override. The launcher adds its startup hook automatically. If you previously configured `spawn-at-startup "cosmic-ext-alternative-startup"`, you can remove that old hook. If your config also starts a separate panel or wallpaper tool, disable those startup commands for this session to avoid duplicate desktop components. [Niri configuration paths and autostart](https://niri-wm.github.io/niri/Integrating-niri.html)

Use Niri’s configured quit binding or run `niri msg action quit` to end the session. COSMIC features that depend on compositor-specific Wayland protocols may have limited functionality.

## Uninstall

Run `sudo just uninstall` from this directory. If you installed with a custom prefix, pass the same arguments to `uninstall`.

## License

GPL-3.0-only.
