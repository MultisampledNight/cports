pkgname = "dssim"
pkgver = "3.4.0"
pkgrel = 0
build_style = "cargo"
make_env = {
    # todo: https://crates.io/crates/libaom-sys
    "LIB_AOM_STATIC_LIB_PATH": "/usr/lib",
    "LIB_AOM_INCLUDE_PATH": "/usr/include",
    "LIB_AOM_PKG_CONFIG_PATH": "/usr/lib/pkgconfig",
}
make_build_args = ["--features=avif"]
hostmakedepends = ["cargo-auditable", "cmake", "pkgconf"]
makedepends = ["libaom-devel-static"]
pkgdesc = "Image similarity comparison using a SSIM derivate"
license = "AGPL-3.0-only"
url = "https://github.com/kornelski/dssim"
source = f"{url}/archive/refs/tags/{pkgver}.tar.gz"
sha256 = "5267e79f4604558d9f24ce02aa20597396a9b052d0ad1b2f8000d4d6bd162126"


def post_install(self):
    self.install_license("LICENSE")
