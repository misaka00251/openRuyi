# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           go-osstat
%define go_import_path  github.com/mackerelio/go-osstat

Name:           go-github-mackerelio-go-osstat
Version:        0.2.9
Release:        %autorelease
Summary:        This is a library to get system metrics like cpu load and memory usage
License:        Apache-2.0
URL:            https://github.com/mackerelio/go-osstat
#!RemoteAsset:  sha256:aef772f41290fdffb8c1a33f4122bcc5930838414790156b23fdc970916f75bc
Source0:        https://github.com/mackerelio/go-osstat/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(golang.org/x/sys)

Provides:       go(github.com/mackerelio/go-osstat) = %{version}

Requires:       go(golang.org/x/sys)

%description
OS system statistics library for Go

This is a library to get system metrics like cpu load and memory usage.
The library is created for mackerel-agent.

%files
%doc README.md
%license LICENSE.txt
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog
