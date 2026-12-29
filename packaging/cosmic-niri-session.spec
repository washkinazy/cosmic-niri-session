Name:           cosmic-niri-session
# x-release-please-start-version
Version:        0.1.1
# x-release-please-end
Release:        1%{?dist}
Summary:        COSMIC desktop session using the Niri compositor
License:        GPL-3.0-only
URL:            https://github.com/washkinazy/cosmic-niri-session
Source0:        %{url}/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildArch:      noarch

BuildRequires:  desktop-file-utils
BuildRequires:  python3
Requires:       cosmic-session >= 1.12.0
Requires:       niri >= 26.04
Requires:       python3 >= 3.9
Requires:       /usr/bin/dbus-run-session
Requires:       /usr/bin/dbus-update-activation-environment

%description
Adds the COSMIC: Niri Session option to Wayland display managers. Niri
handles windows and workspaces while cosmic-session starts the COSMIC
desktop components.

%prep
%autosetup

%build

%install
install -Dm0755 start-cosmic-niri %{buildroot}%{_bindir}/start-cosmic-niri
install -d %{buildroot}%{_datadir}/wayland-sessions
sed 's|@PREFIX@/bin|%{_bindir}|g' cosmic-niri.desktop.in \
    > %{buildroot}%{_datadir}/wayland-sessions/cosmic-niri.desktop
chmod 0644 %{buildroot}%{_datadir}/wayland-sessions/cosmic-niri.desktop

%check
python3 -c 'from pathlib import Path; p = Path("start-cosmic-niri"); compile(p.read_bytes(), str(p), "exec")'
desktop-file-validate %{buildroot}%{_datadir}/wayland-sessions/cosmic-niri.desktop
grep -Fx 'Exec=%{_bindir}/start-cosmic-niri' %{buildroot}%{_datadir}/wayland-sessions/cosmic-niri.desktop
grep -Fx 'TryExec=%{_bindir}/start-cosmic-niri' %{buildroot}%{_datadir}/wayland-sessions/cosmic-niri.desktop
test -x %{buildroot}%{_bindir}/start-cosmic-niri

%files
%license LICENSE
%doc README.md
%{_bindir}/start-cosmic-niri
%{_datadir}/wayland-sessions/cosmic-niri.desktop

%changelog
* Tue Dec 29 2026 Washkinazy <noreply@github.com> - 0.1.0-1
- Initial COPR package
