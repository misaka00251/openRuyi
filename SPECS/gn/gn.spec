# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
# SPDX-FileContributor: Li Guan <guanli.oerv@isrc.iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

%global commit 29828383fc3a513c12161d717ed78e5c176db978
%global shortcommit 2982838

Name:           gn
Version:        0+git20261218.%{shortcommit}
Release:        %autorelease
Summary:        Generate Ninja build files from GN descriptions
License:        BSD-3-Clause AND LicenseRef-openRuyi-Public-Domain AND Unicode-DFS-2016 AND ICU
URL:            https://gn.googlesource.com/gn/
VCS:            git:https://gn.googlesource.com/gn
#!RemoteAsset:  git+https://gn.googlesource.com/gn#%{commit}
#!CreateArchive
Source0:        %{name}-%{commit}.tar.gz

# https://src.fedoraproject.org/rpms/gn/blob/a77660e6bf24ba5796d79dfb8864b0ff451b78b1/f/0002-Downstream-only-do-not-build-with-Wno-format.patch
Patch2000:      2000-Do-not-build-with-Wno-format.patch
# https://src.fedoraproject.org/rpms/gn/blob/a77660e6bf24ba5796d79dfb8864b0ff451b78b1/f/0003-Downstream-only-omit-check_formatter-test.patch
Patch2001:      2001-omit-check_formatter-test.patch

BuildRequires:  gcc-c++
BuildRequires:  ninja
BuildRequires:  pkgconfig(python3)
BuildRequires:  python-srpm-macros

%description
GN reads a project's build descriptions and emits Ninja rules for its
targets. It also lists build arguments, target relationships and files.

%prep
%autosetup -p1 -n %{name}-%{commit}
cp -p src/base/third_party/icu/LICENSE ICU-LICENSE.txt

%build
%set_build_flags
%{python3} build/gen.py --allow-warnings --no-last-commit-position --no-static-libstdc++ --no-strip
PV=%{version}
PV_NUM=${PV##*git}
PV_NUM=${PV_NUM%%.*}
cat >out/last_commit_position.h <<HEADER
#ifndef OUT_LAST_COMMIT_POSITION_H_
#define OUT_LAST_COMMIT_POSITION_H_
#define LAST_COMMIT_POSITION_NUM ${PV_NUM}
#define LAST_COMMIT_POSITION "${PV}"
#endif  // OUT_LAST_COMMIT_POSITION_H_
HEADER
%ninja_build -C out

%install
install -Dpm 0755 out/gn %{buildroot}%{_bindir}/gn

%check
# Run the upstream command, parser and build-file generation tests.
out/gn_unittests

%files
%doc AUTHORS README.md
%license LICENSE ICU-LICENSE.txt
%{_bindir}/gn

%changelog
%autochangelog
