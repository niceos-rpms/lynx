#%%global devrel dev.12
%global devrel %{nil}

Name:           lynx
Version:        2.9.2
Release:        1%{?dist}
License:        GPL-2.0-only
URL:            https://lynx.invisible-island.net/
Source0:        https://invisible-island.net/archives/lynx/tarballs/lynx%{version}%{devrel}.tar.bz2

Patch0:         lynx-2.8.9-niceos.patch
# patch preparing upstream sources for rpmbuild, in particular for parallel make
Patch1:         https://src.fedoraproject.org/rpms/lynx/raw/rawhide/f/lynx-2.8.9-build.patch
# prompt user before executing command via a lynxcgi link even in advanced mode,
# as the actual URL may not be shown but hidden behind an HTTP redirect and set
# TRUSTED_LYNXCGI:none in lynx.cfg to disable all lynxcgi URLs by default
# [CVE-2008-4690]
Patch2:         https://src.fedoraproject.org/rpms/lynx/raw/rawhide/f/lynx-CVE-2008-4690.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Summary:        Lynx text-based web browser
Summary(ru):    Текстовый веб-браузер Lynx

Provides:       text-www-browser
Provides:       webclient

BuildRequires:  brotli-devel
BuildRequires:  bzip2-devel
BuildRequires:  dos2unix
BuildRequires:  gcc
BuildRequires:  gettext
BuildRequires:  gnupg2
BuildRequires:  libidn2-devel
BuildRequires:  make
BuildRequires:  ncurses-devel
BuildRequires:  openssl-devel
BuildRequires:  unzip
BuildRequires:  zip
BuildRequires:  zlib-devel

%description
Lynx is a text-based web browser that allows viewing web pages from a terminal.
It supports link navigation, HTML document viewing and form handling. Lynx is
well suited for servers and low-resource environments.

%description -l ru
Lynx — текстовый веб-браузер, который позволяет просматривать веб-страницы в
командной строке. Он поддерживает навигацию по ссылкам, просмотр HTML-документов
и работу с формами. Lynx подходит для использования на серверах и в средах с
ограниченными ресурсами.

%prep
%autosetup -p1 -n lynx%{version}%{devrel}

%{!?_pkgdocdir: %global _pkgdocdir %{_docdir}/%{name}-%{version}}
sed -e "s,^HELPFILE:.*,HELPFILE:file://localhost%{_pkgdocdir}/lynx_help/lynx_help_main.html,g" -i lynx.cfg

#%if 0%{?rhel} && !0%{?eln}
#sed -e 's,^STARTFILE:.*,STARTFILE:file:/usr/share/doc/HTML/en-US/index.html,' -i lynx.cfg
#%endif

%build
# These options are specified explicitly below but are also defaults in 2.9.0:
#   --enable-addrlist-page
#   --enable-cjk
#   --enable-file-upload
#   --enable-japanese-utf8
#   --enable-justify-elts
#   --enable-locale-charset
#   --enable-persistent-cookies
#   --enable-prettysrc
#   --enable-read-eta
#   --enable-scrollbar
#   --enable-source-cache
#   --with-brotli
#   --with-bzlib
#   --with-zlib
%configure --libdir=/etc            \
    --disable-font-switch           \
    --disable-rpath-hack            \
    --enable-addrlist-page          \
    --enable-charset-choice         \
    --enable-cgi-links              \
    --enable-cjk                    \
    --enable-debug                  \
    --enable-default-colors         \
    --enable-externs                \
    --enable-file-upload            \
    --enable-gzip-help              \
    --enable-internal-links         \
    --enable-ipv6                   \
    --enable-japanese-utf8          \
    --enable-justify-elts           \
    --enable-locale-charset         \
    --enable-kbd-layout             \
    --enable-libjs                  \
    --enable-nls                    \
    --enable-nsl-fork               \
    --enable-persistent-cookies     \
    --enable-prettysrc              \
    --enable-read-eta               \
    --enable-scrollbar              \
    --enable-source-cache           \
    --enable-warnings               \
    --with-screen=ncursesw          \
    --with-ssl=%{_libdir}           \
    --with-brotli                   \
    --with-bzlib                    \
    --with-zlib                     \
    ac_cv_path_RLOGIN=/usr/bin/rlogin

%make_build

%install
chmod -x samples/mailto-form.pl
%make_install

# remove unneeded files
rm -f docs/{OS-390.announce,README.jp}
rm -f samples/*.bat

# convert line endings
dos2unix samples/lynx-demo.cfg
dos2unix samples/midnight.lss

cat >%{buildroot}%{_sysconfdir}/lynx-site.cfg <<EOF
# Place any local lynx configuration options (proxies etc.) here.
EOF

%find_lang %{name}

%files -f %{name}.lang
%license COPYING
%doc docs README samples
%doc test lynx.hlp lynx_help
%{_bindir}/lynx
%{_mandir}/man1/lynx.1.*
%config(noreplace) %{_sysconfdir}/lynx.cfg
%config(noreplace) %{_sysconfdir}/lynx.lss
%config(noreplace,missingok) %{_sysconfdir}/lynx-site.cfg

%changelog
* Sat Jan 10 2026 NiceOS Team <niceos@ncsgp.ru> - 2.9.2-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
