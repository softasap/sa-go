sa-go
=====

[![Build Status](https://github.com/softasap/sa-go/workflows/CI/badge.svg?event=push)](https://github.com/softasap/sa-go/actions?query=workflow%3ACI)


Installs basic go language setup


Example of use:

```yaml

     - {
         role: "sa-go"
       }

```

Advanced:

```yaml


     - {
         role: "sa-go",
         go_version: 1.27.5
       }


```


Install source and version policy
---------------------------------

The role installs Go from the official upstream binary tarball (not the
distribution package), unpacked to `/usr/local/go`, with `PATH`/`GOPATH`
exported for all users via `/etc/profile.d/go_path.sh`.

- Default version: **1.27.5** (current upstream stable as of Dec 2026).
  The previous default was `1.12.3`.
- Download host: **`https://dl.google.com/go`**. The legacy
  `https://storage.googleapis.com/golang` bucket now returns HTTP 403 for
  direct tarball fetches, so the download URL has been switched to the live
  canonical endpoint (`go.dev/dl` redirects here).
- The tarball SHA-256 is validated on download (`go_sha256` in
  `defaults/main.yml`, taken from `https://go.dev/dl/?mode=json`).
- Overridable defaults: `go_version`, `go_download_base`, `go_platform`
  (default `linux-amd64`), `go_sha256`.


Usage with ansible galaxy workflow
----------------------------------

If you installed the `sa-go` role using the command


`
   ansible-galaxy install softasap.sa-go
`

the role will be available in the folder `library/softasap.sa-go`
Please adjust the path accordingly.

```YAML

     - {
         role: "softasap.sa-go"
       }

```


Test matrix
-----------

The role is tested with Molecule against a 4-platform libvirt matrix
(ubuntu2404, debian13, rocky9, alpine319) plus a docker scenario
(ubuntu2404 + ubuntu2604). The verify step asserts the installed `go`
version and runs a functional acceptance check that compiles and executes a
trivial hello-world program end-to-end.


Copyright and license
---------------------

Code is dual licensed under the [BSD 3 clause] (https://opensource.org/licenses/BSD-3-Clause) and the [MIT License] (http://opensource.org/licenses/MIT). Choose the one that suits you best.

Reach us:

Subscribe for roles updates at [FB] (https://www.facebook.com/SoftAsap/)

Join gitter discussion channel at [Gitter](https://gitter.im/softasap)

Discover other roles at  http://www.softasap.com/roles/registry_generated.html

visit our blog at http://www.softasap.com/blog/archive.html
