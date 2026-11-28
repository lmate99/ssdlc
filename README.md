# ssdlc

A secure software supply chain demo, from commit to cluster, built with free and open-source tools.

## Planned flow

| Stage | Tool |
|---|---|
| Secrets scanning | TruffleHog |
| SAST | Semgrep |
| IaC scanning | KICS |
| Base images | Docker Hardened Images |
| SBOM | Syft |
| Dependency scanning | Grype (on the Syft SBOM) |
| Image scanning | Trivy |
| CBOM | cbomkit-theia |
| Signing and attestations | Cosign (keyless) |
| Admission control | Kyverno (on a kind cluster in CI) |
| DAST | OWASP ZAP |

## Demo apps

Three placeholder apps give the pipeline something to scan. They are deliberately minimal.

| App | Path | Stack | Base images (build / runtime) |
|---|---|---|---|
| Python | `apps/python` | Flask + gunicorn | `dhi.io/python` dev / runtime |
| Java | `apps/java` | JDK HttpServer + Jackson, Maven wrapper | `dhi.io/eclipse-temurin` JDK dev / JRE |
| Rust | `apps/rust` | axum + tokio | `dhi.io/rust` Alpine dev / `dhi.io/static` |

Every app:
- listens on port `8080`
- serves `GET /` and `GET /health`
- uses a multi-stage build, so the runtime image has no shell or package manager
- runs as the image's default non-root user

Base image tags are `ARG`s at the top of each Dockerfile, so you can change them without editing the build steps.

### Building locally

Pulling Docker Hardened Images needs a free Docker Hub account:

```sh
docker login dhi.io
docker build -t ssdlc-python apps/python
docker run --rm -p 8080:8080 ssdlc-python
curl localhost:8080/health
```
