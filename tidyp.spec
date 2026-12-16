%define libname %mklibname %{name}
%define develname %mklibname %name -d

Summary:	Program for tidying up messy HTML
Name:		tidyp
Version:	1.04
Release:	15
Group:		Text tools
License:	W3C License
URL:		https://github.com/petdance/tidyp
Source0:	https://github.com/petdance/tidyp/archive/refs/tags/%{version}.tar.gz
Patch0:		tidy-20081224cvs-fix-format-errors.patch

BuildRequires:	autoconf
BuildRequires:	automake
BuildRequires:	slibtool
BuildRequires:	make
%description
tidyp is a program that can validate your HTML, as well as modify it to be more
clean and standard. tidyp does not validate HTML 5.

libtidyp is the library on which the program is based. It can be used by any
other program that can interface to it. The Perl module HTML::Tidy is based on
this library, allowing Perl programmers to easily validate HTML.

tidyp is a fork of the tidy project.

%package -n	%{libname}
Summary:	Main library for %{name}
Group:		System/Libraries

%description -n	%{libname}
This package contains the library needed to run programs dynamically
linked with %{name}.

%package -n	%{develname}
Summary:	Headers for developing programs that will use %{name}
Group:		Development/Other
Requires:	%{libname} = %{EVRD}
Provides:	%{name}-devel = %{version}-%{release}

%description -n	%{develname}
This package contains the headers that programmers will need to develop
applications which will use %{name}.

%prep
%autosetup -p1
%configure
# slibtoolize installs ltmain.sh, and that file exits 0. The generated
# libtool script then builds nothing, so bin cannot find libtidyp.la.
cat > libtool << 'EOF'
#!/bin/sh
exec slibtool-shared "$@"
EOF
chmod +x libtool

%build
%make_build

%install
%make_install

%files
%doc README ChangeLog
%{_bindir}/*

%files -n %{libname}
%{_libdir}/*.so.*

%files -n %{develname}
%{_includedir}/*
%{_libdir}/*.so
