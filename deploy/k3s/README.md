# Dormant chemistry static site

Preparation only. The current nginx root is `/var/www/chemistry_site` on
server-100; the source `index.html` matches the deployed file. No backend or
server-side user data is required for the static HTML, assets and service
worker. Origin marker: HTTP 200, title `Молярная масса и состав`.

The pinned one-worker image was built on server-88 from commit
`96c2d7324068138d3d855a0857f2b91806c7cd0d` and published with registry digest
`sha256:59364d5110529c1c9b11caeabfdc2a9381a78b679bb09a4a8d2c8fab6d77b335`.
The registry manifest, config and all layers were verified by digest and size.
On 2026-12-21 the actual image matched live bodies and content types for `/`,
`/.well-known/assetlinks.json`, `/sw.js` and `/manifest.webmanifest`, but
ETag and Last-Modified differed for each; the missing-path status matched 404
but its default response body differed. Exact header/body parity is **not**
established and remains a cutover blocker if exact parity is required.
An earlier isolated test of the previous image matched the live root, assetlinks,
and service worker bodies and content types. Each returned 200 with the old public ETag,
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
