# Version is injected by packaging/rpm/Makefile via `zfr version`.
# RPM Version cannot contain '-'; use `zfr version -r` (hyphens → '_').
# srcversion is the unsanitized Meson/git version and names the tarball.
%{!?version:%global version 0.0.0}
%{!?srcversion:%global srcversion %{version}}

Name:           onoff
Version:        %{version}
Release:        1%{?dist}
Summary:        Filename-based functionality toggler (enable/disable)

License:        AGPL-3.0-or-later
URL:            https://github.com/lenik/onoff
Packager:       Lenik (谢继雷) <onoff@bodz.net>
Source0:        %{name}-%{srcversion}.tar.xz

%global debug_package %{nil}
BuildArch:      noarch
BuildRequires:  meson
BuildRequires:  ninja-build
BuildRequires:  asciidoctor
BuildRequires:  gettext
Requires:       bash-shlib

%description
Filename-based functionality toggler (enable/disable)

%prep
%setup -q -n %{name}-%{srcversion}

%build
meson setup build \
    --prefix=%{_prefix} \
    --bindir=%{_bindir} \
    --datadir=%{_datadir} \
    --mandir=%{_mandir} \
    --sysconfdir=%{_sysconfdir} \
    --localstatedir=%{_localstatedir} \
    --buildtype=plain
meson compile -C build

%install
meson install -C build --destdir=%{buildroot}

%files
%{_bindir}/on
%{_bindir}/off
%{_bindir}/onoff
%{_bindir}/onoff-img
%{_datadir}/bash-completion/completions/onoff
%{_datadir}/onoff/
%{_datadir}/setup/%{name}/
%{_datadir}/locale/*/LC_MESSAGES/onoff.mo
%{_mandir}/man1/onoff.1*
%{_mandir}/man1/onoff-img.1*
%{_mandir}/*/man1/onoff.1*
%{_mandir}/*/man1/onoff-img.1*
%{_datadir}/doc/onoff/
%changelog
* Thu Aug 20 2026 Lenik (谢继雷) <lenik@bodz.net>
- Align spec with debian/control (Meson, AGPL-3.0-or-later).
- Version comes from `zfr version`, the same method meson.build uses.
