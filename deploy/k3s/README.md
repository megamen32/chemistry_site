# Dormant chemistry static site

Preparation only. The current nginx root is `/var/www/chemistry_site` on
server-100; the source `index.html` matches the deployed file. No backend or
server-side user data is required for the static HTML, assets and service
worker. Origin marker: HTTP 200, title `Молярная масса и состав`.

Build `deploy/k3s/Dockerfile` from a clean archive of commit
`3022cda9bbacd587a5c7713d4fb2328c6b3e9c8a` in an approved build environment,
then publish and verify the exact image tag in `site.yaml`. No image was built
or pushed here. Before a future apply, compare all deployed static files and
nginx behavior with the image, including `/.well-known/assetlinks.json`, and
verify exact and wildcard interceptor host uniqueness.

No public Ingress is included. The deployment starts at zero replicas; the
KEDA interceptor wakes it and scales to zero after 900 seconds without
traffic. Applying the ScaledObject is itself an activation prerequisite, not
part of this preparation. Coordinate ingress and test cold start, assets,
service worker and Android association before any cutover.

Rollback a future cutover by restoring the current nginx static-root route to
`/var/www/chemistry_site` through the ingress owner's normal workflow. The
existing static root and data must remain untouched.
