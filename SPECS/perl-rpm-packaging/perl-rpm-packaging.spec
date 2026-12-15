# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: Zheng Junjie <zhengjunjie@iscas.ac.cn>
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

Name:           perl-rpm-packaging
Version:        1.3
Release:        %autorelease
Summary:        RPM dependency generator for Perl
License:        GPL-2.0-or-later
URL:            https://github.com/rpm-software-management/perl-rpm-packaging
#!RemoteAsset:  sha256:ba13fc71ccc40391f439d993d48e0362498cae650f071de9a1b3cb7a282f89a6
Source0:        https://github.com/rpm-software-management/perl-rpm-packaging/archive/refs/tags/v%{version}.tar.gz#/%{name}-%{version}.tar.gz
BuildArch:      noarch

# Otherwise nothing provides perl >= 1:5.26, we don't have Epoch (yet??)
Patch2000:      2000-perl.req-Drop-hardcoded-epoch-and-normalize-Perl-ver.patch

Requires:       perl

%description
Tools for packaging Perl projects with rpm

%prep
%autosetup -p1

%install
mkdir -p %{buildroot}%{_fileattrsdir}
install -Dm0644 fileattrs/* %{buildroot}%{_fileattrsdir}
install -Dm0755 scripts/* %{buildroot}%{_rpmconfigdir}

%files
%doc README.md
%{_fileattrsdir}/perl.attr
%{_fileattrsdir}/perllib.attr
%{_rpmconfigdir}/perl.prov
%{_rpmconfigdir}/perl.req

%changelog
%autochangelog
