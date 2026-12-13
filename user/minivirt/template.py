pkgname = "minivirt"
pkgver = "0_git20221112"
_gitrev = "e62f333b4794aca40cc23e98ef9b9b12cc1a4fca"
pkgrel = 0
build_style = "python_pep517"
hostmakedepends = ["python-build", "python-installer", "python-poetry-core"]
depends = ["python-boto3", "python-pyyaml", "python-click"]
checkdepends = ["python-pytest", "curl"]
pkgdesc = "Lightweight virtual machine manager"
license = "MIT"
url = "https://github.com/mgax/minivirt"
source = f"{url}/archive/{_gitrev}.tar.gz"
sha256 = "0633d4d1c10e3870876ce2a6f712dd716b87d0d227f2a67c320843c645ff68c8"
# depend on network access
options = ["!check"]


def post_install(self):
    self.install_license("LICENSE")
