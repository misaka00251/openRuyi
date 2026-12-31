# SPDX-FileCopyrightText: (C) 2025 Institute of Software, Chinese Academy of Sciences (ISCAS)
# SPDX-FileCopyrightText: (C) 2025 openRuyi Project Contributors
# SPDX-FileContributor: misaka00251 <liuxin@iscas.ac.cn>
#
# SPDX-License-Identifier: MulanPSL-2.0

# Gradually migrate Chromium to system dependencies due to limited build resources.
# Tiers indicate integration complexity and maintenance risk, not a mandatory migration order.
#
# Tier 1: Stable C-ABI libraries with mature interfaces and proven distribution support.
# FLAC, Fontconfig, FreeType, libdrm, libjpeg, Opus, libffi
#
# Tier 2: Established replacements requiring broader functional and performance testing.
# dav1d, libwebp, HarfBuzz, Zstd, CRC32C, Brotli
#
# Tier 3: Dependencies with coupled libraries, GN targets, or architecture-specific behavior.
# libxml2, libxslt, zlib, minizip, Highway, simdutf, OpenH264 (!!)
#
# Tier 4: Multimedia integration requiring codec, ABI, and playback compatibility.
# FFmpeg
#
# Tier 5: Libraries requiring careful C++ ABI, standard library, or runtime compatibility.
# ICU, RE2, Snappy, WOFF2, jsoncpp
#
# Tier 6: Libraries requiring coordinated upstream integration and dependency management.
# Abseil, Protobuf
#
# Continuous review: Chromium components tightly coupled to upstream internals.
# V8, Blink, BoringSSL, Skia, PDFium, WebRTC
%bcond system_brotli 1
%bcond system_crc32c 1
%bcond system_dav1d 1
%bcond system_double_conversion 0
# Enable YouTube playback?
%bcond system_ffmpeg 0
%bcond system_flac 1
%bcond system_fontconfig 1
%bcond system_freetype 1
%bcond system_harfbuzz 1
%bcond system_highway 1
%bcond system_icu 0
%bcond system_jsoncpp 0
# PDFium Color Management Engine
%bcond system_lcms 1
# We don't have this one
%bcond system_libaom 0
# Can't do shit about this, unbundleable in M159
%bcond system_libavif 0
%bcond system_libdrm 1
%bcond system_libjpeg 1
# Blink uses rust internally, for png
%bcond system_libpng 0
%bcond system_libsecret 0
%bcond system_libusbx 0
%bcond system_libwebp 1
%bcond system_libxml 1
%bcond system_libxslt 1
%bcond system_minizip 1
# We don't talk about fight club
%bcond system_openh264 0
%bcond system_opus 1
%bcond system_re2 0
%bcond system_simdutf 1
%bcond system_snappy 0
%bcond system_woff2 0
%bcond system_zstd 1

Name:           chromium
# Please see README.chromium for more information about this package.
Version:        159.0.8154.112
Release:        %autorelease
Summary:        Open-source browser project from Google
License:        BSD-3-Clause AND LGPL-2.1-or-later
URL:            https://www.chromium.org/Home/
VCS:            git:https://chromium.googlesource.com/chromium/src.git
#!RemoteAsset:  sha256:3a8baafad4d3c8d02d4be08255a64494e5f00487aaeb678a1a15f33b91d8b9ba
Source0:        https://commondatastorage.googleapis.com/chromium-browser-official/chromium-%{version}-lite.tar.xz

# From ungoogled-chromiumPR#3966
# Disable tsgo for the WebUI and point devtools at the system tsc binary
Patch2000:      2000-use-system-typescript.patch
# build/linux/unbundle/zstd.gn is missing :headers
Patch2001:      2001-zstd-header-deps.patch
# Use openRuyi clang paths and clang_base_path for bindgen
Patch2002:      2002-update-clang-toolchain-path.patch
# Drop removed core::simd::LaneCount/SupportedLaneCount bounds for Rust >=1.95
Patch2003:      2003-rust-1.95-bytemuck.patch
# We do have newer nodejs otherwise chromium won't be happy
Patch2004:      2004-nodejs-version-check.patch
# Allow unstable drop_guard feature required by Crubit e9d340b support/ctor.rs on Rust 1.99
Patch2005:      2005-allow-drop-guard-in-crubit.patch
# SwiftShader uses JITLink (ObjectLinkingLayer) on RISC-V, which requires bundled llvm-16.0
Patch2006:      2006-switch-swiftshader-to-llvm-16.patch
# # Fix incomplete type 'llvm::DFAPacketizer' when building SwiftShader llvm-16.0
Patch2007:      2007-swiftshader-missing-include.patch

# Toolchains
BuildRequires:  bindgen
BuildRequires:  crubit-devel
BuildRequires:  clang
BuildRequires:  clang-tools-extra
BuildRequires:  compiler-rt
BuildRequires:  esbuild
# One of the python scripts invokes git to look for a hash
BuildRequires:  git-core
BuildRequires:  gn
BuildRequires:  go
BuildRequires:  gperf
BuildRequires:  java-latest-openjdk-headless
BuildRequires:  lld
BuildRequires:  llvm
BuildRequires:  llvm-devel
BuildRequires:  ninja
BuildRequires:  nodejs
BuildRequires:  pkgconfig(python3)
BuildRequires:  python-clang
BuildRequires:  rust
BuildRequires:  rustc-dev
BuildRequires:  typescript
# Qt
BuildRequires:  pkgconfig(Qt6Core)
BuildRequires:  pkgconfig(Qt6Widgets)
# Golang...
BuildRequires:  go(github.com/evanw/esbuild)

# Must-have Libraries
BuildRequires:  pkgconfig(alsa)
BuildRequires:  pkgconfig(atk-bridge-2.0)
BuildRequires:  pkgconfig(cairo)
BuildRequires:  pkgconfig(cups)
BuildRequires:  pkgconfig(dbus-1)
BuildRequires:  pkgconfig(dri)
BuildRequires:  pkgconfig(expat)
BuildRequires:  pkgconfig(gbm)
BuildRequires:  pkgconfig(glib-2.0)
BuildRequires:  glibc-devel
BuildRequires:  pkgconfig(gtk+-3.0)
BuildRequires:  hicolor-icon-theme
BuildRequires:  pkgconfig(libcurl)
BuildRequires:  pkgconfig(libcap)
BuildRequires:  pkgconfig(libffi)
BuildRequires:  pkgconfig(libgcrypt)
BuildRequires:  pkgconfig(libpulse)
BuildRequires:  pkgconfig(libpci)
BuildRequires:  pkgconfig(libpipewire-0.3)
BuildRequires:  pkgconfig(libspa-0.2)
BuildRequires:  pkgconfig(libva)
BuildRequires:  pkgconfig(nss)
# For remote desktop
BuildRequires:  systemd
BuildRequires:  pkgconfig(pam)

# Libraries
%if %{with system_brotli}
BuildRequires:  pkgconfig(libbrotlicommon)
%endif
%if %{with system_crc32c}
BuildRequires:  cmake(Crc32c)
%endif
%if %{with system_dav1d}
BuildRequires:  pkgconfig(dav1d)
%endif
%if %{with system_double_conversion}
BuildRequires:  pkgconfig(double-conversion)
%endif
%if %{with system_ffmpeg}
BuildRequires: pkgconfig(libavcodec)
BuildRequires: pkgconfig(libavfilter)
BuildRequires: pkgconfig(libavformat)
BuildRequires: pkgconfig(libavutil)
%endif
%if %{with system_flac}
BuildRequires:  pkgconfig(flac)
%endif
%if %{with system_fontconfig}
BuildRequires:  pkgconfig(fontconfig)
%endif
%if %{with system_freetype}
BuildRequires:  pkgconfig(freetype2)
%endif
%if %{with system_harfbuzz}
BuildRequires:  pkgconfig(harfbuzz)
%endif
%if %{with system_highway}
BuildRequires:  pkgconfig(libhwy)
%endif
%if %{with system_icu}
BuildRequires:  pkgconfig(icu-i18n)
%endif
%if %{with system_jsoncpp}
BuildRequires:  pkgconfig(jsoncpp)
%endif
%if %{with system_lcms}
BuildRequires:  pkgconfig(lcms2)
%endif
%if %{with system_libaom}
BuildRequires:  pkgconfig(aom)
%endif
%if %{with system_libavif}
BuildRequires:  pkgconfig(libavif)
%endif
%if %{with system_libdrm}
BuildRequires:  pkgconfig(libdrm)
%endif
%if %{with system_libjpeg}
BuildRequires:  pkgconfig(libjpeg)
%endif
%if %{with system_libpng}
BuildRequires:  pkgconfig(libpng)
%endif
%if %{with system_libsecret}
BuildRequires:  pkgconfig(libsecret-1)
%endif
%if %{with system_libusbx}
BuildRequires:  pkgconfig(libusb-1.0)
%endif
%if %{with system_libwebp}
BuildRequires:  pkgconfig(libwebp)
%endif
%if %{with system_libxml}
BuildRequires:  pkgconfig(libxml-2.0)
%endif
%if %{with system_libxslt}
BuildRequires:  pkgconfig(libxslt)
%endif
%if %{with system_minizip}
BuildRequires:  pkgconfig(minizip)
BuildRequires:  pkgconfig(zlib)
%endif
%if %{with system_openh264}
BuildRequires:  pkgconfig(openh264)
%endif
%if %{with system_opus}
BuildRequires:  pkgconfig(opus)
%endif
%if %{with system_re2}
BuildRequires:  pkgconfig(re2)
%endif
%if %{with system_simdutf}
BuildRequires:  pkgconfig(simdutf)
%endif
%if %{with system_snappy}
BuildRequires:  pkgconfig(snappy)
%endif
%if %{with system_woff2}
BuildRequires:  pkgconfig(libwoff2common)
%endif
%if %{with system_zstd}
BuildRequires:  pkgconfig(libzstd)
%endif

%description
Chromium is an open-source browser project that aims to build a safer,
faster, and more stable way for all users to experience the web.

%prep
%autosetup -p1 -n chromium-%{version}

# Fix User-Agent
sed -i "s/Linux x86_64/Linux %{_arch}/" components/embedder_support/user_agent_utils.cc

# Allow build with system libraries
sed -i 's/OFFICIAL_BUILD/GOOGLE_CHROME_BUILD/' tools/generate_shim_headers/generate_shim_headers.py

# Use nodejs, esbuild, gn, gperf, go provided by openRuyi
mkdir -p third_party/node/linux/node-linux-x64/bin
ln -sf $(which node) third_party/node/linux/node-linux-x64/bin/node
mkdir -p third_party/devtools-frontend/src/third_party/esbuild
ln -sf $(which esbuild) third_party/devtools-frontend/src/third_party/esbuild/esbuild
mkdir -p buildtools/linux64/
ln -sf $(which gn) buildtools/linux64/gn
mkdir -p third_party/gperf/cipd/bin
ln -fs $(which gperf) third_party/gperf/cipd/bin/gperf
goarch="$(go env GOARCH)"
mkdir -p third_party/dawn/tools/golang/linux-${goarch}/bin
ln -sf $(which go) third_party/dawn/tools/golang/linux-${goarch}/bin/go
# Use system python3 instead of the hermetic cpython3 interpreter
mkdir -p third_party/cpython3/host/bin
cp $(which python3) third_party/cpython3/host/bin/python3
# Use crubit provided by openRuyi
mkdir -p third_party/rust-toolchain/crubit/bin \
         third_party/rust-toolchain/crubit/lib/third_party
ln -sf %{_bindir}/cc_bindings_from_rs third_party/rust-toolchain/crubit/bin/cc_bindings_from_rs
ln -sf %{_bindir}/rs_bindings_from_cc third_party/rust-toolchain/crubit/bin/rs_bindings_from_cc
cp -a %{_datadir}/crubit third_party/rust-toolchain/crubit/lib/third_party/crubit

%if %{with system_simdutf}
rm -f third_party/simdutf/simdutf.h third_party/simdutf/simdutf.cpp
%endif

# We packaged newer version of crubit - 251
# Upstream Crubit (e9d340b) moved support/rs_std:rs_std_cpp to support/rs:rs_cpp
sed -i 's|support/rs_std:rs_std_cpp|support/rs:rs_cpp|' build/rust/crubit/BUILD.gn
# Upstream Crubit (e9d340b) made enum_api_v2 the default and removed the feature flag
sed -i '/"enum_api_v2",/d' build/rust/gni_impl/cpp_api_from_rust.gni

# Fk you chromium gn
# Disable gn strict include checking (default since gn 5262954)
if ! grep -q '^check_includes_strict' build/config/BUILDCONFIG.gn ; then
  sed -i '1i check_includes_strict = false\n' build/config/BUILDCONFIG.gn
fi

# Clang >=23 requires the earlier AllocToken pointer-split mode.
# https://github.com/llvm/llvm-project/pull/228492
sed -i 's/-falloc-token-mode=typefunchashpointersplit/-falloc-token-mode=typehashpointersplit/' \
  build/config/sanitizers/BUILD.gn

%ifarch riscv64
%if "%{?openruyi_riscv_arch}" == "-march=rva23u64"
# openRuyi rva23 builds rustc with the riscv64a23-unknown-linux-gnu target triple
sed -i 's/riscv64gc-unknown-linux-gnu/riscv64a23-unknown-linux-gnu/g' build/config/rust.gni build/rust/known-target-triples.txt
%endif
%endif

%build
# Set toolchain
export PYTHON=python3
export CC=clang
export CXX=clang++
export AR=ar
export NM=nm
export CFLAGS="-Wno-unknown-warning-option"
export CXXFLAGS="-Wno-unknown-warning-option"
# need for error: the option `Z` is only accepted on the nightly compiler
export RUSTC_BOOTSTRAP=1
# Set rustc and clang version
rustc_version="$(%{_bindir}/rustc --version | cut -d' ' -f2)"
clang_version="$(clang --version | sed -n 's/clang version //p')"
if [[ $(echo ${clang_version} | cut -d. -f1) -ge 16 ]]; then
  clang_version="$(echo ${clang_version} | cut -d. -f1)"
fi
clang_base_path="$(clang --version | grep InstalledDir | cut -d' ' -f2 | sed 's#/bin##')"
# Set rust bindgen root
rust_bindgen_root="%{_prefix}"
rust_sysroot_absolute="$(%{_bindir}/rustc --print sysroot)"
python_site_packages_root=$(python3 -c "import site; print(site.getsitepackages()[0])")

# Now we need to create the configuration for GN
# Available options: out/Release/gn args --list out/Release/
chromium_gn_define=""

# 1. Build mode, optimization & debug
chromium_gn_define+=" is_official_build=true"
chromium_gn_define+=" is_debug=false"
chromium_gn_define+=" is_component_build=false"
chromium_gn_define+=" use_thin_lto=true"
%ifarch x86_64
chromium_gn_define+=" is_cfi=true"
%else
chromium_gn_define+=" is_cfi=false"
%endif
chromium_gn_define+=" symbol_level=0"
chromium_gn_define+=" blink_symbol_level=0"
chromium_gn_define+=" dcheck_always_on=false"
chromium_gn_define+=" dcheck_is_configurable=false"
chromium_gn_define+=" enable_iterator_debugging=false"
chromium_gn_define+=" treat_warnings_as_errors=false"
chromium_gn_define+=" fatal_linker_warnings=false"
chromium_gn_define+=" disable_fieldtrial_testing_config=true"
chromium_gn_define+=" use_unofficial_version_number=true"
# Because we use system clang and we don't want to cause problems
chromium_gn_define+=" chrome_pgo_phase=0"

# 2. System toolchain & C++ standard library
# Use custom coolchain
chromium_gn_define+=" custom_toolchain=\"//build/toolchain/linux/unbundle:default\""
chromium_gn_define+=" host_toolchain=\"//build/toolchain/linux/unbundle:default\""
# Use everything we provide
chromium_gn_define+=" use_sysroot=false"
chromium_gn_define+=" is_clang=true"
chromium_gn_define+=" clang_base_path=\"$clang_base_path\""
chromium_gn_define+=" clang_version=\"$clang_version\""
chromium_gn_define+=" clang_use_chrome_plugins=false"
chromium_gn_define+=" use_lld=true"
chromium_gn_define+=" use_clang_modules=false"
chromium_gn_define+=" system_libdir=\"%{_lib}\""
# Use system clang to build Chromium libc++
chromium_gn_define+=" use_custom_libcxx=true"

# 3. Rust related
chromium_gn_define+=" rust_sysroot_absolute=\"$rust_sysroot_absolute\""
chromium_gn_define+=" rust_bindgen_root=\"$rust_bindgen_root\""
chromium_gn_define+=" rustc_version=\"$rustc_version\""
chromium_gn_define+=" rust_crubit_root=\"//third_party/rust-toolchain/crubit/\""
# Include extra backtrace rlibs required by the system Rust stdlib
chromium_gn_define+=" added_rust_stdlib_libs=[\"addr2line\",\"adler2\",\"gimli\",\"miniz_oxide\"]"

# 4. V8
chromium_gn_define+=" v8_use_metagen=true"
chromium_gn_define+=" v8_metagen_libclang_so=\"$(llvm-config --libdir)/libclang.so\""
chromium_gn_define+=" v8_metagen_libclang_bindings_dir=\"$python_site_packages_root\""
chromium_gn_define+=" v8_enable_backtrace=false"
chromium_gn_define+=" use_v8_context_snapshot=true"
chromium_gn_define+=" v8_use_external_startup_data=true"

# 5. FFmpeg, Codec & WebRTC
chromium_gn_define+=" proprietary_codecs=true"
chromium_gn_define+=" ffmpeg_branding=\"Chrome\""
%if %{with system_ffmpeg}
chromium_gn_define+=" is_component_ffmpeg=true enable_ffmpeg_video_decoders=true media_use_ffmpeg=true"
%else
chromium_gn_define+=" is_component_ffmpeg=false enable_ffmpeg_video_decoders=false media_use_ffmpeg=true"
%endif
# TODO: However we don't have OpenH264... What to do now?
chromium_gn_define+=" media_use_openh264=true"
chromium_gn_define+=" rtc_use_h264=true"
# error: no member named 'bPsnrY' in 'Source_Picture_s'
chromium_gn_define+=" rtc_video_psnr=false"
# Bring your own Widebine
chromium_gn_define+=" enable_widevine=true"
chromium_gn_define+=" use_vaapi=true"

# 6. PipeWire & PulseAudio
chromium_gn_define+=" rtc_use_pipewire=true"
chromium_gn_define+=" rtc_link_pipewire=true"
chromium_gn_define+=" use_pulseaudio=true"
chromium_gn_define+=" link_pulseaudio=true"

# 7. GTK, Qt & Desktop
chromium_gn_define+=" use_gtk=true"
chromium_gn_define+=" gtk_version=3"
chromium_gn_define+=" use_qt6=true"
chromium_gn_define+=" moc_qt6_path=\"$(%{__qt6_qmake} -query QT_HOST_LIBEXECS)\""
chromium_gn_define+=" use_gio=true"
chromium_gn_define+=" use_dbus=true"
chromium_gn_define+=" use_cups=true"
chromium_gn_define+=" use_kerberos=true"
chromium_gn_define+=" use_aura=true"
# Really...
chromium_gn_define+=" enable_vr=false"
chromium_gn_define+=" enable_vulkan=true"
%ifarch x86_64
chromium_gn_define+=" use_swiftshader_with_subzero=true"
%else
chromium_gn_define+=" use_swiftshader_with_subzero=false"
%endif

# 8. System libraries
# First method: GN parameter
chromium_gn_define+=" use_system_libffi=true"
%if %{with system_lcms}
chromium_gn_define+=" use_system_lcms2=true"
%endif
# Another method: replace_gn_files.py
system_libs=()
%if %{with system_brotli}
system_libs+=(brotli)
%endif
%if %{with system_crc32c}
system_libs+=(crc32c)
%endif
%if %{with system_dav1d}
system_libs+=(dav1d)
%endif
%if %{with system_double_conversion}
system_libs+=(double-conversion)
%endif
%if %{with system_ffmpeg}
system_libs+=(ffmpeg)
%endif
%if %{with system_flac}
system_libs+=(flac)
%endif
%if %{with system_fontconfig}
system_libs+=(fontconfig)
%endif
%if %{with system_freetype}
system_libs+=(freetype)
%endif
%if %{with system_harfbuzz}
system_libs+=(harfbuzz)
%endif
%if %{with system_highway}
system_libs+=(highway)
%endif
%if %{with system_icu}
system_libs+=(icu)
%endif
%if %{with system_jsoncpp}
system_libs+=(jsoncpp)
%endif
%if %{with system_libaom}
system_libs+=(libaom)
%endif
%if %{with system_libavif}
system_libs+=(libavif)
%endif
%if %{with system_libdrm}
system_libs+=(libdrm)
%endif
%if %{with system_libjpeg}
system_libs+=(libjpeg)
%endif
%if %{with system_libpng}
system_libs+=(libpng)
%endif
%if %{with system_libsecret}
system_libs+=(libsecret)
%endif
%if %{with system_libusbx}
system_libs+=(libusb)
%endif
%if %{with system_libwebp}
system_libs+=(libwebp)
%endif
%if %{with system_libxml}
system_libs+=(libxml)
%endif
%if %{with system_libxslt}
system_libs+=(libxslt)
%endif
%if %{with system_minizip}
system_libs+=(zlib)
%endif
%if %{with system_openh264}
system_libs+=(openh264)
%endif
%if %{with system_opus}
system_libs+=(opus)
%endif
%if %{with system_re2}
system_libs+=(re2)
%endif
%if %{with system_simdutf}
system_libs+=(simdutf)
%endif
%if %{with system_snappy}
system_libs+=(snappy)
%endif
%if %{with system_woff2}
system_libs+=(woff2)
%endif
%if %{with system_zstd}
system_libs+=(zstd)
%endif

build/linux/unbundle/replace_gn_files.py --system-libraries ${system_libs[@]}

# 9. Memory allocation, frontend & testing components
chromium_gn_define+=" use_allocator_shim=true"
chromium_gn_define+=" use_partition_alloc=true"
chromium_gn_define+=" angle_has_histograms=false"
chromium_gn_define+=" enable_hangout_services_extension=true"
# Build faster, maybe enable in the future
chromium_gn_define+=" optimize_webui=false"
chromium_gn_define+=" devtools_bundle=false"
chromium_gn_define+=" blink_enable_generated_code_formatting=false"
# Also build faster if we only build the browser itself
chromium_gn_define+=" build_dawn_tests=false"
chromium_gn_define+=" enable_perfetto_unittests=false"
# We can't have this obviously
chromium_gn_define+=" safe_browsing_use_unrar=false"
# https://www.chromium.org/developers/how-tos/api-keys/
# Note: This key is for openRuyi use ONLY.
# For your own distribution, please get your own set of keys.
chromium_gn_define+=" google_api_key=\"AIzaSyCDhVX2-W7S_ZY6EwTI7EGposJvw_LRrwU\""

# 10. openRuyi Related
# We uses wayland only proudly
chromium_gn_define+=" use_ozone=true"
chromium_gn_define+=" ozone_auto_platforms=false"
chromium_gn_define+=" ozone_platform_x11=false"
chromium_gn_define+=" ozone_platform_wayland=true"
chromium_gn_define+=" ozone_platform_headless=true"
chromium_gn_define+=" ozone_platform=\"wayland\""

# Configuration is now complete, let's build the browser.
gn gen --args="${chromium_gn_define}" out/Release

ninja -v %{?_smp_mflags} -C out/Release chrome chrome_sandbox chromedriver

%install
mkdir -p %{buildroot}%{_bindir}
mkdir -p %{buildroot}%{_libdir}/chromium/locales
mkdir -p %{buildroot}%{_sysconfdir}/%{name}

%files
%doc AUTHORS
%license LICENSE
%{_bindir}/chromium-browser
