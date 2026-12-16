# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           perl-POSIX-strptime
Version:        0.13
Release:        %autorelease
Summary:        Perl extension to the POSIX date parsing strptime(3) function
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/dist/POSIX-strptime
#!RemoteAsset:  sha256:a818109829e35a4ac79677d68063865f40c87c99ca7f3a20890177a8f8e5c277
Source0:        https://www.cpan.org/authors/id/G/GO/GOZER/POSIX-strptime-%{version}.tar.gz
BuildSystem:    perlmaker

BuildOption(build):  INSTALLDIRS=vendor OPTIMIZE="%{optflags}"

BuildRequires:  make
BuildRequires:  perl-rpm-packaging
BuildRequires:  perl-rpm-macros
BuildRequires:  perl-macros
BuildRequires:  perl(ExtUtils::MakeMaker)
BuildRequires:  perl(Test::More)
BuildRequires:  perl(XSLoader)

%description
Perl interface to strptime(3)

%files -f %{name}.files
%doc Changes

%changelog
%autochangelog
