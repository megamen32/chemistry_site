# Dormant chemistry static site

Preparation only. The current nginx root is `/var/www/chemistry_site` on
server-100; the source `index.html` matches the deployed file. No backend or
server-side user data is required for the static HTML, assets and service
worker. Origin marker: HTTP 200, title `Молярная масса и состав`.

The pinned image was built on server-88 from commit
`1669663d690e402f648d4e88c86d32fdddade0dc` with 256 MiB and one CPU build
limits, and published with registry digest
`sha256:5f33584a981ff57aa6c1819545e4be5f7599573343d3da5ed21261eeb64a1518`.
On 2026-12-21 isolated HTTP matched the live root, assetlinks, and service
worker bodies and content types. Each returned 200 with the old public ETag,
304 with its own current ETag, and 200 for an unrelated stale ETag; returned
bodies matched the public files. ETag and Last-Modified differ due to image
file timestamps, while Cache-Control was absent on both responses. Before any
future apply recheck all files and exact and wildcard interceptor overlaps.

No public Ingress is included. The deployment starts at zero replicas; the
KEDA interceptor wakes it and scales to zero after 900 seconds without
traffic. Applying the ScaledObject is itself an activation prerequisite, not
part of this preparation. Coordinate ingress and test cold start, assets,
service worker and Android association before any cutover.

Rollback a future cutover by restoring the current nginx static-root route to
`/var/www/chemistry_site` through the ingress owner's normal workflow. The
existing static root and data must remain untouched.
