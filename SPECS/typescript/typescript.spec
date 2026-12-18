# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           tsc
%define go_import_path  github.com/microsoft/TypeScript/tsc

Name:           typescript
Version:        7.1.2
Release:        %autorelease
Summary:        TypeScript compiler written in Go
License:        Apache-2.0
URL:            https://www.typescriptlang.org/
VCS:            git:https://github.com/microsoft/TypeScript
#!RemoteAsset:  sha256:d6b2903e9ba50144a3d5580bdc9d59e80f0a0534574f4afee94088574b727fca
Source0:        https://github.com/microsoft/TypeScript/archive/refs/tags/v%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go-rpm-macros
BuildRequires:  go(github.com/Microsoft/go-winio)
BuildRequires:  go(github.com/google/go-cmp)
BuildRequires:  go(github.com/klauspost/compress)
BuildRequires:  go(github.com/mackerelio/go-osstat)
BuildRequires:  go(github.com/peter-evans/patience)
BuildRequires:  go(github.com/zeebo/xxh3)
BuildRequires:  go(golang.org/x/sync)
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go(golang.org/x/term)
BuildRequires:  go(golang.org/x/text)
BuildRequires:  go(gotest.tools/v3)

%description
TypeScript is a superset of JavaScript that compiles to clean JavaScript output.

%prep -a
rm -rf %{_builddir}/go/src/%{go_import_path}
cd tsc
%go_prep
# Remove dev/lint tools that require unpackaged dependencies (go-macho, golangci).
rm -rf %{_builddir}/go/src/%{go_import_path}/tools/cmd/machotool \
       %{_builddir}/go/src/%{go_import_path}/tools/customlint

%build -p
cd %{_builddir}/go/src/%{go_import_path}/cmd/tsc

%install -p
cd %{_builddir}/go/src/%{go_import_path}/cmd/tsc

%files
%license LICENSE.txt
%{_bindir}/tsc

%changelog
%autochangelog
