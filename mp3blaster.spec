#
# Conditional build:
%bcond_with	lirc	# LIRC support
%bcond_with	nas	# NAS audio output support
%bcond_without	oss	# OSS audio output support
%bcond_without	sdl	# SDL audio output support
#
Summary:	ncurses-based based MP3 player
Summary(pl.UTF-8):	Odtwarzacz plików MP3 bazowany na ncurses
Name:		mp3blaster
Version:	3.2.6
Release:	1
License:	GPL
Group:		Applications/Sound
Source0:	https://downloads.sourceforge.net/mp3blaster/%{name}-%{version}.tar.gz
# Source0-md5:	e3172472365c13bca0df521817891d67
Patch1:		%{name}-misc.patch
Patch2:		%{name}-gcc15.patch
URL:		http://mp3blaster.sourceforge.net/
%{?with_sdl:BuildRequires:	SDL-devel}
BuildRequires:	autoconf >= 2.59
BuildRequires:	automake
BuildRequires:	libsidplay-devel
BuildRequires:	libstdc++-devel
BuildRequires:	libvorbis-devel >= 1:1.0
%{?with_lirc:BuildRequires:	lirc-devel}
%{?with_nas:BuildRequires:	nas-devel}
BuildRequires:	ncurses-devel >= 5.2
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
mp3blaster is an interactive text-based MP3 player. One of the unique
features of this player is the ability to divide a playlist into
groups (albums). Therefore, the play order can be adjusted with great
flexibility.

%description -l pl.UTF-8
mp3blaster to interaktywny odtwarzacz plików MP3 pracujący w trybie
tekstowym. Jedną z wyjątkowych cech tego odtwarzacza jest możliwość
dzielenia list odtwarzanych plików na grupy (albumy). Dzięki temu
kolejność odtwarzania może być dobierana w bardzo elastyczny sposób.

%prep
%setup -q
#%%patch1 -p1  # check me!!!
%patch -P2 -p1

%build
%{__aclocal}
%{__autoconf}
%{__autoheader}
%{__automake}
%configure \
	%{?with_lirc:--with-lirc} \
	%{?with_nas:--with-nas} \
	--with-oggvorbis \
	%{!?with_oss:--without-oss} \
	%{!?with_sdl:--without-sdl}

%{__make}

%install
rm -rf $RPM_BUILD_ROOT

%{__make} install \
	DESTDIR=$RPM_BUILD_ROOT

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc AUTHORS CREDITS ChangeLog FAQ README TODO
%attr(755,root,root) %{_bindir}/mp3blaster
%attr(755,root,root) %{_bindir}/mp3tag
%attr(755,root,root) %{_bindir}/nmixer
%attr(755,root,root) %{_bindir}/splay
%{_datadir}/mp3blaster
%{_mandir}/man1/mp3blaster.1*
%{_mandir}/man1/nmixer.1*
%{_mandir}/man1/splay.1*
