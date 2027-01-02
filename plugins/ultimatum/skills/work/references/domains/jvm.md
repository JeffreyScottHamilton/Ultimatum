# Java, Spring Boot and Quarkus

Read when the change is in Java, Spring Boot, Quarkus, JPA, MyBatis or tinystruct code, or a Maven or Gradle build fails.

Find the framework, Java version and build tool first; the wrong idiom is the most common mistake here.

## House rules

- Records for data, sealed types for closed sets, `Optional` as a return type only, constructor injection, final fields.
- Controller or resource validates and maps, service decides, repository stores. DTOs at the edge, never entities.
- Unchecked, named exceptions with one central handler. Do not log and rethrow.

## Persistence

- JPA: every association lazy; fetch joins, entity graphs or projections per use case. `open-in-view` off. `equals` must work before an id exists. `@Version` on edited rows. `@Transactional` belongs on the service, does nothing on a call within the same class, and is read-only for reads.
- Paging with a collection fetch join happens in memory: page ids first.
- MyBatis: `#{}` binds, `${}` pastes text. Use `${}` only for names picked from a fixed list. Batch inserts, explicit result maps, paging plugin configured once.
- Schema changes through Flyway or Liquibase; `ddl-auto` is `validate` or `none` outside tests.

## Spring Boot

- Security: deny by default in one `SecurityFilterChain`; method security for ownership. Disable CSRF only for stateless token APIs. Expose only the health actuator publicly.
- Outside calls get timeouts, bounded retries and a fallback that is visible in metrics. Events that must follow a commit use an after-commit listener or an outbox.
- Test slices (`@WebMvcTest`, `@DataJpaTest`), then few full-context tests with Testcontainers.

## Quarkus

- CDI scopes, constructor injection, no private `@Inject` (native image). Build-time and run-time config differ: check which one a key is.
- Never block the event loop; use `@Blocking`, virtual threads, or a reactive client from end to end.
- `quarkus dev` for the loop, `@QuarkusTest` with Dev Services, and run the native test only if native is shipped. Register reflection where needed.

## tinystruct

Actions map methods to paths that work from both HTTP and the command line. Use the framework's own JSON and data classes as the project does, and check the installed version's docs; it is small and changes.

## Build-fix order

First compiler error, then JDK version, then the dependency tree (`mvn dependency:tree`, `./gradlew dependencies`), then annotation processors. Change one version at a time and prefer the platform BOM.

## Checks

`./mvnw verify` or `./gradlew check`, with the repo's Checkstyle, SpotBugs or Error Prone, and the dependency scan it already uses.
