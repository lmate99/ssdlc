ARG BUILD_IMAGE=dhi.io/rust:1.86-alpine3.22-dev
ARG RUNTIME_IMAGE=dhi.io/static:20250419

FROM ${BUILD_IMAGE} AS build
WORKDIR /src
COPY Cargo.toml .
COPY src src
RUN cargo build --release

FROM ${RUNTIME_IMAGE}
COPY --from=build /src/target/release/app /app
EXPOSE 8080
CMD ["/app"]
