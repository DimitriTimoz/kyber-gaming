# Bundled Linux Kyber client

Linux x86-64 packages include the separate `kyclient` executable and runtime from
[Kyber Desktop 0.29.0](https://gitlab.com/kyber/apps/kyber-desktop/-/tree/0.29.0),
built for Ubuntu 24.04. Linux distributions with older system libraries are not
supported by this build. The native client uses the system's input and video
libraries (`libinput10 libva2 libva-drm2 libva-wayland2 libva-x11-2 libvdpau1`
on Ubuntu).

Kyber Desktop is copyright Kyber SAS and is redistributed under the GNU Affero
General Public License, version 3 or later. See `COPYING.AGPLv3` shipped beside
this notice. The bundled runtime libraries retain their own licenses.

The upstream binary is from the [Ubuntu build job](https://gitlab.com/kyber/apps/kyber-desktop/-/jobs/17041766015).
The [source at the exact revision](https://gitlab.com/kyber/apps/kyber-desktop/-/tree/0cf0d039e6899befe5aefbe016224f6a183d4740)
includes the build scripts, dependency build recipes, and pinned submodules.
To retrieve the source and its submodules:

```sh
git clone https://gitlab.com/kyber/apps/kyber-desktop.git
cd kyber-desktop
git checkout 0cf0d039e6899befe5aefbe016224f6a183d4740
git submodule update --init --recursive
```
