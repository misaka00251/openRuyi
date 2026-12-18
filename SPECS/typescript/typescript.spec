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
mkdir -p _gopath/src/github.com/microsoft/TypeScript
mv tsc _gopath/src/github.com/microsoft/TypeScript/tsc

%build
%go_common
export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
export GOPATH="$PWD/_gopath:/usr/share/gocode"
%__go build %{go_build_flags_default} -o %{_builddir}/%{_name} %{go_import_path}/cmd/tsc

%install
install -Dpm 0755 %{_builddir}/%{_name} %{buildroot}%{_bindir}/tsc

%check
export GO111MODULE=off
export GOWORK=off
export GOPATH="$PWD/_gopath:/usr/share/gocode"
export GOFLAGS=
export GODEBUG=asynctimerchan=0
cd _gopath/src/%{go_import_path}
%__go test -v ./...

%files
%license LICENSE.txt
%{_bindir}/tsc

%changelog
%autochangelog
