# SPDX-FileCopyrightText: (C) 2026 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2026 openRuyi Project Contributors
#
# SPDX-License-Identifier: MulanPSL-2.0

%define _name           esbuild
%define go_import_path  github.com/evanw/esbuild
%define node_modules    %{_prefix}/lib/node_modules

Name:           esbuild
Version:        0.28.2
Release:        %autorelease
Summary:        JavaScript and CSS bundler and minifier written in Go
License:        MIT
URL:            https://github.com/evanw/esbuild
#!RemoteAsset:  sha256:300162f899361d9f0263065f8728ef9086dcfc1a3d36bcbc4e0abe5de9c58bf8
Source0:        https://github.com/evanw/esbuild/archive/v%{version}.tar.gz#/%{_name}-%{version}.tar.gz
BuildSystem:    golang

BuildRequires:  go
BuildRequires:  go(golang.org/x/sys)
BuildRequires:  go-rpm-macros
BuildRequires:  nodejs

%description
Esbuild is a JavaScript and CSS bundler and minifier implemented in Go.

%package     -n go-github-evanw-esbuild
Summary:        Go source for the esbuild API and CLI
BuildArch:      noarch
Provides:       go(%{go_import_path}) = %{version}
Provides:       go(%{go_import_path}/pkg/api) = %{version}
Provides:       go(%{go_import_path}/pkg/cli) = %{version}
Requires:       go(golang.org/x/sys)

%description -n go-github-evanw-esbuild
Esbuild is a JavaScript and CSS bundler and minifier implemented in Go. This
package installs the complete Go module, including its public API and CLI
packages.

%package     -n nodejs-esbuild
Summary:        Extremely fast JavaScript bundler and minifier
Requires:       %{name}%{?_isa} = %{version}-%{release}
Requires:       nodejs

%description -n nodejs-esbuild
Esbuild is a JavaScript and CSS bundler and minifier implemented in Go. This
package installs the javascript library.

%build -p
cd %{_builddir}/go/src/%{go_import_path}/cmd/esbuild

%build -a
cd ../..
node scripts/esbuild.js "$PWD/cmd/esbuild/esbuild" --neutral

%install -p
mkdir -p %{_builddir}/go-source
cp -a cmd internal pkg go.mod go.sum %{_builddir}/go-source/
cd %{_builddir}/go-source
%buildsystem_golangmodules_install

# Default Go install step looks for the executable in the current directory
cd %{_builddir}/go/src/%{go_import_path}/cmd/esbuild

%install -a
# Return to the ROOT folder.
cd ../..

# Detect the Node.js platform name.
node_platform=$(node -p 'process.platform + "-" + process.arch')

# Install the esbuild JavaScript module.
install -d %{buildroot}%{node_modules}/esbuild
cp -pr npm/esbuild/lib %{buildroot}%{node_modules}/esbuild/
install -m 0644 npm/esbuild/package.json %{buildroot}%{node_modules}/esbuild/

# Install the platform-specific module.
install -d %{buildroot}%{node_modules}/@esbuild/${node_platform}/bin
install -m 0644 npm/@esbuild/${node_platform}/package.json \
    %{buildroot}%{node_modules}/@esbuild/${node_platform}/
ln -sr %{buildroot}%{_bindir}/esbuild \
    %{buildroot}%{node_modules}/@esbuild/${node_platform}/bin/esbuild


%files
%doc README.md
%license LICENSE.md
%{_bindir}/esbuild

%files -n go-github-evanw-esbuild
%doc README.md
%license LICENSE.md
%{go_sys_gopath}/%{go_import_path}

%files -n nodejs-esbuild
%license npm/esbuild/LICENSE.md
%{node_modules}/esbuild
%dir %{node_modules}/@esbuild
%{node_modules}/@esbuild/linux-*

%changelog
%autochangelog
