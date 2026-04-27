Name:           chrpath
Version:        0.16
Release:        1%{?dist}
Summary:        Modifies the dynamic library load path of ELF executables and libraries
Summary(ru):    Изменяет путь загрузки динамических библиотек (RPATH) в ELF-файлах
License:        GPL-2.0-or-later
URL:            https://alioth.debian.org/projects/chrpath/
Source0:        http://deb.debian.org/debian/pool/main/c/chrpath/chrpath_%{version}.orig.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildRequires:  gcc
BuildRequires:  make

%description
chrpath is a utility for modifying the RPATH/RUNPATH entries in ELF executables
and shared libraries. This is useful for adjusting dynamic linker search paths
after installation or for fixing incorrect embedded paths.

%description -l ru
chrpath позволяет изменять записи RPATH/RUNPATH в ELF-исполняемых файлах и
разделяемых библиотеках. Это полезно для корректировки путей поиска динамических
библиотек после установки или для исправления неверно заданных путей.

%prep
%autosetup -p1

%build
%configure
%make_build

%check
make check

%install
%make_install
rm -fr %{buildroot}/usr/doc

%files
%defattr(-,root,root,-)
%license COPYING
%doc AUTHORS README NEWS ChangeLog*
%{_bindir}/chrpath
%{_mandir}/man1/chrpath.1*

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 0.16-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
