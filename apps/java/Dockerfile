ARG BUILD_IMAGE=dhi.io/eclipse-temurin:21-jdk-debian13-dev
ARG RUNTIME_IMAGE=dhi.io/eclipse-temurin:21-jre-debian13

FROM ${BUILD_IMAGE} AS build
WORKDIR /src
COPY .mvn .mvn
COPY mvnw pom.xml ./
RUN ./mvnw -B -q dependency:go-offline
COPY src src
RUN ./mvnw -B -q package -DskipTests

FROM ${RUNTIME_IMAGE}
WORKDIR /app
COPY --from=build /src/target/app.jar app.jar
EXPOSE 8080
CMD ["java", "-jar", "/app/app.jar"]
