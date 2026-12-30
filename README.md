# Cosmic Niri Session

Adds a **COSMIC: Niri Session** login option. Niri manages windows, workspaces, and keybindings. COSMIC starts and manages its desktop components through `cosmic-session`.

## Requirements

- COSMIC desktop with the modern `cosmic-session` compositor IPC. This module targets `cosmic-session` 1.12 and its environment-only IPC.
- Niri with support for a startup command after `--` (26.04 verified).
- Python 3.9 or newer, a session D-Bus, and `dbus-update-activation-environment` for D-Bus and systemd activation. The launcher uses `dbus-run-session` if it can't find a session bus.
- `just` for installation and `desktop-file-validate` for `just check`.

Drakulix's demo used an IPC bridge that also forwarded privileged Wayland connections. The current COSMIC IPC only needs an environment message. This module launches Niri as the compositor child of `cosmic-session` and uses Niri's command-line startup hook to collect `WAYLAND_DISPLAY`, `NIRI_SOCKET`, and optional `DISPLAY`. It updates the activation environment before notifying COSMIC that Niri is ready. [Original demo](https://github.com/Drakulix/cosmic-ext-extra-sessions/blob/main/HowThisWorks.md) · [Current compositor IPC](https://github.com/pop-os/cosmic-comp/blob/master/cosmic-comp-ipc/src/lib.rs)

On systemd, the launcher stops desktop portal services left running by a previous login after publishing the new display environment. D-Bus can then start them on the new display using your existing Niri portal preferences.

## Install and log in

### Fedora RPM

On Fedora 44, Fedora 45, or Rawhide, enable the COPR and install the package.

```sh
sudo dnf copr enable washkinazy/cosmic-niri-session
sudo dnf install cosmic-niri-session
```

The RPM installs the launcher in `/usr/bin` and the session entry in
`/usr/share/wayland-sessions`. If you previously installed this module from
source with the default prefix, run `sudo just uninstall` from the checkout
to remove that copy from `/usr/local`.

### From source

Run from this directory.

```sh
just check
sudo just install
```

Log out and choose **COSMIC: Niri Session** from the display manager's session menu. The default install uses `/usr/local/bin` and `/usr/local/share/wayland-sessions`. The old **COSMIC on niri** entry from `cosmic-ext-extra-sessions` uses a separate file, typically `/usr/local/share/wayland-sessions/cosmic-ext-niri.desktop`.

For packaging, `just install /tmp/stage /usr` stages both files with the final executable path in the session entry. To update a previous install in `/usr`, run `sudo just install "" /usr`.

## Niri configuration

Niri reads its usual config, including the `NIRI_CONFIG` override. The launcher adds its startup hook automatically. If you previously configured `spawn-at-startup "cosmic-ext-alternative-startup"`, you can remove that old hook. If your config also starts a separate panel or wallpaper tool, disable those startup commands for this session to avoid duplicate desktop components. [Niri configuration paths and autostart](https://niri-wm.github.io/niri/Integrating-niri.html)

Use Niri’s configured quit binding or run `niri msg action quit` to end the session. COSMIC features that depend on compositor-specific Wayland protocols may have limited functionality.

### Idle display power, locking, and suspend

With Niri 26.04 and COSMIC Idle 1.12, the idle daemon exits before registering
its timers and `cosmic-session` keeps restarting it. The display-off and suspend
timeouts in COSMIC Settings therefore have no effect, and automatic locking
after display-off never runs. [COSMIC Idle startup and timers](https://github.com/pop-os/cosmic-idle/blob/epoch-1.12.0/src/main.rs#L131-L290)

Niri 26.04 provides Wayland idle notifications. COSMIC Idle also requires
`zwlr_output_power_manager_v1` to switch displays off and
`wp_single_pixel_buffer_manager_v1` for the fade. Niri 26.04 exposes neither.
The open per-output power control PR would address the display power
requirement. Single-pixel buffers would still need support. [Niri PR #3192](https://github.com/niri-wm/niri/pull/3192)

## Uninstall

For the RPM, run `sudo dnf remove cosmic-niri-session`. For a source install,
run `sudo just uninstall` from this directory. Pass the same prefix if you
used a custom one.

## License

GPL-3.0-only.
