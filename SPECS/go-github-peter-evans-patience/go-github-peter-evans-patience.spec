# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           patience
%define go_import_path  github.com/peter-evans/patience

Name:           go-github-peter-evans-patience
Version:        0.3.0
Release:        %autorelease
Summary:        Implements the Patience Diff algorithm
License:        MIT
URL:            https://github.com/peter-evans/patience
#!RemoteAsset:  sha256:7068c03c1100a49557588802548565ec8dd4f666fe8a77c08916c611ed130353
Source0:        https://github.com/peter-evans/patience/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildArch:      noarch
BuildSystem:    golangmodules

BuildRequires:  go
BuildRequires:  go-rpm-macros

Provides:       go(github.com/peter-evans/patience) = %{version}

%description
This library generates line-oriented diffs between source and
destination inputs, using the Patience Diff algorithm.

%files
%doc README.md
%license LICENSE
%{go_sys_gopath}/%{go_import_path}

%changelog
%autochangelog

