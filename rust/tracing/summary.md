## tutorial_rust_tracing.html

Summary: `tracing_subscriber::registy().with(layer1).with(layer2.init()` register a global subscriber, which is used by macros like `info!` and `debug!` to log typed data.

### core idea of a tracing library
While a program runs, it emits events -- records that something happened at this instant. Each event has a **level** describing urgency:
- TRACE: most detailed, step-by-step internal execution. Very verbose, used to chasing a specific bug
- DEBUG: developer-facing diagnostic details about internal decisions and state. Useful during development, filtered out in production
- INFO: normal, expected lifecycle milestones worth recording in production
- WARN
- ERROR

###  cargo run --quiet > human.txt 2> events.jsonl
The human-readable layer is written to stdout and Json layer is written to stderr as in  the definitions. They are redirected to files above.

```rs
let human = fmt::layer()
    .with_writer(io::stdout)
    //...;
let json = fmt::layer()
    .json()
    //...
    .with_writer(io::stderr)
    //...
```

### span with `#[tracing::instrument]`

A span is a named, timed unit of work with key-value fields that becomes the current context while entered, so every event recorded inside it automatically carries its identity and fields.

Examples of spans:
- Function/method span — #[instrument] on a handler or helper; the default unit.
- Request/operation span — an inbound HTTP request, RPC, job, or command boundary; the trace root you correlate by.
- External dependency/I/O span — a DB query, outbound RPC/HTTP call, or cache access; where latency and failures usually happen.

Function span Examples

```rs
// @[tracing::instrument] turns this function as a span as
// {"user":"alice","name":"handle_request"}
// where function name is field "name" and parameter is field "user"
#[tracing::instrument]
async fn handle_request(user: &str) -> bool { ... }

// the folloing skip (ignore) function parameter "tag" but add a new field "role"
// with value "reader".
// {"role":"reader","user":"alice","name":"fetch_user"}
#[tracing::instrument(skip(tag), fields(role = "reader"))]
async fn fetch_user(user: &str, tag: String) -> Option<u64> { ... }
```

### span with `span!()` macro

Manually define a span and enter the span

```rs
// "span":{"action":"lookup","name":"audit"}
// Level::INFO controls how the span is filtered
let action = "lookup";
let audit_span = span!(Level::INFO, "audit", action);

// "level":"INFO","fields":{"message":"audit written"}
// event level info! is independent from span level although inside the span
audit_span.in_scope(|| {info!("audit written");});
```
