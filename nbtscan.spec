Name:		nbtscan
Version:	1.7.2
Release:	1
Summary:	Tool to gather NetBIOS info from Windows networks
License:	GPL-2.0-or-later
Group:		Networking/Other
URL:		https://github.com/resurrecting-open-source-projects/nbtscan
Source0:	https://github.com/resurrecting-open-source-projects/nbtscan/archive/refs/tags/%{version}.tar.gz#/nbtscan-%{version}.tar.gz

BuildSystem:	autotools
BuildRequires:	automake

%description
NBTscan scans an IP range for NetBIOS name information. It sends a
status query to each address and prints the reply. 1.6 replaced the
old makefile with autotools. 1.7.2 fixes build warnings, memory leaks,
and 'make dist'.

%prep -a
autoreconf -fi

%files
%doc AUTHORS ChangeLog README.md COPYING
%{_bindir}/nbtscan
%{_mandir}/man1/nbtscan.1*
