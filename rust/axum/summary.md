# Axum

### mental image:
Basics
- axum server for REST API endpoints
- HTTP request in, HTTP response back
- authentication: register, login, session id, and cookies 
- middleware: modify request and response

Advanced
- WebSocket allow bidirectional real time communication between a client and a server, thus between two or more clients and a server
- SSE: A SSE endpoint accepts a normal HTTP request and sends back a long-lived HTTP response where the body is a stream of bytes. Browser's JavaScript API `EventSource` connects to the SSE endpoint and processes the stream.


## tutorial_rust_axum.html
All axum server does is: receive a HTTP request and send back a HTTP response.

With a little more details: axum's core loop is, step by step:
1. receive HTTP request
2. match the request to a route
3. run extractors to pull typed data out of the request
4. call the handler
5. convert handler's return value into an HTTP response



### Axum server entry point

```rust
let state = AppState {...};
let app = Router::new()
    .route("/", get(root)).
    rounte("/notes", get(list_notes).post(create_note))..
    .with_state(state);
let listener = tokio::net::TcpListener::bind("127.0.0.1:3000").await.unwrap();
axum::serve(listener, app).await.unwrap();
```

### Router
A type for composing handlers and services.

Routing: a server decide what to run by looking at two things:
- the HTTP method
- the URL path

```rust
let app = Router::new()
    .route("/", get(root))
    // add one GET and one POST endpoint at the same path
    // get(list_notes) returns a MethodRouter with its GET slot
    // filled. The .post(create_note) fill the POST slot of the
    // the same MethodRouter
    .route("/notes", get(list_notes).post(create_note))
    .route("/notes/{id}", get(get_note))
    .with_state(state);
```

### Handlers
A handler is an `async fn` whose arguments are extractors and whose return type implements `IntoResponse`.

### Extractor
Extractors are types for how handler read the request -- path, query, body, headers, or shared state -- all in the function signature.

Built-in extractors: `State`, `Path`, `Query`, `Json`, `Request`, ...

### Path parameters
`Path<T>` turns the path parameters `{...}` declaired in the route into a typed Rust value, for example `{id}` in `"/notes/{id}`.

How `Path<T>` works, for `GET /notes/42`:
- Router matches the path against `.route("/notes/{id}", get(get_note))` (src/main.rs:115) and captures `id = "42"`.
- That capture map `{"id": "42"}` is attached to the request before the handler runs.
- `Path<u64>` uses the type u64 to drive deserialization of the single captured value: `"42".parse::<u64>() → 42`, yielding `Path(42).` The key "id" is only used for name-based targets (struct/HashMap); for a scalar it's ignored.
- `Path(id): Path<u64>` (src/main.rs:74) pattern-matches the tuple struct `Path(42),` binding `id = 42`. The name `id` is an arbitrary local binding, unrelated to `{id}`.

### Query parameters
`Query<T>` deserializes the URL's query string (everything after `?`) into struct `T`.

How `Query<T>` works for `GET /notes?limit=10`
- Router first match path `GET /notes` against `.router("/notes", get(list_notes)....)`
- `Query<ListQuery>` in handler `list_notes` captures the query string to `Query(ListQuery {limit: 10})`
- `Query(q)` pattern match to get `q = ListQuery {limit: 10}`
- note name `limit` in query string must match that in `ListQuery`' field.

### Json<T>: both a body extractor and a respone type

#### as an extractor
`Json<T>` extract the body of a request into type T.

How it works:
- Example request:
    ```
    POST /notes HTTP/1.1
    Host: 127.0.0.1.3000
    Content-type: application/Json  # must be this type

    {"title": "Groceries", "body": "mile, eggs"}
    ```
- This request maps to handler `create_note` in `.route("/notes", get(list_notes).post(create_note))`
- In the handler the extractor `Json<NewNote>` deserializes the body into `NewNote {title: "groceries".to_string(), body: "milk, eggs".to_string(),}`. Body keys need to match struct field.
- `Json(payload)` destructures `payload` to `NewNote {...}`

#### as a response type
`Json<T>` serializes type `T` as part of the response to a request.

How it works for request: `GET /notes/1`
- The request maps to `.route("notes/{id}", get(get_notes))`
- The handler `get_notes` locate the note and return `Ok(Json(note))` where `note` is `Note {id: 1, title: "Welcome".into(), body: "Your fist note".into()}`
- What axum sends back is a full response:
    ```
    HTTP/1.1 200 OK
    Content-type: application/Json

    {"id":1, "title":"Welcom", "body":"Your first note"}
    ```

### Shared state
When building a router in which handlers extract state, the state is provided with `.with_state(...)` at the end.

This state is shared by each request with `Arc::clone` and is extracted by extractor `State<T>`. `State<T>` extractor is used in hadlers that depend on data in state.

The state extraction is straightforward with `State(state): State<T>` destructure in handler parameters.


## tutorial_http_with_axum.html

### HTTP request/response circle
Request:
- routing: method + path + query
- headers: metadata of the request
- body: content sent by client, often json format, need validation
    - 400 Bad Request: wrong format that parser cannot understand 
    - 422 Unprocessible Entity: body violate business rules




## tutorial_authentication_with_axum.html

How the authentication logic works
1. Client POSTs username/password as a HTTP request JSON body to /register.
2. Server hashes the password (Argon2id + random salt) and stores username → hash.
3. Client POSTs username/password as a JSON body to /login.
4. Server verifies the password against the stored hash.
5. On success, server creates a random session ID, stores token → username, and sets it as an HttpOnly, SameSite=Strict cookie. The Set-Cookie: is sent back as HTTP response header.
6. The browser automatically sends the cookie as a Cookie: header with later requests to the site.
7. On protected routes, middleware looks up the cookie's session ID: found → handler runs with the username; missing → 401.
8. Logout deletes the session server-side and clears the cookie.

### argon2: crate for password hashing

**What**: Argon2 is a memory-hard key derivation function chosen as the winner of the Password Hashing Competition (PHC) in July 2015.

**PHC string**: argon2 hashes a password into a PHC string. Here is an example: `$argon2id$v=19$m=65536,t=3,p=4$c29tZXNhbHQ$RdescudvJCsgt3ub+b+dWRWJTmaaJObG`, where
    - each field is separated by `$`
    - `argon2id`: the function variant (others are `argon2i` and `argon2d`)
    - `v=19`: version of the function
    - `m=65536,t=3,p=4`: memory in kb, iterations, parallelsm, together control the speed of hasing. Target 0.5-1 sec per hash. 
    - `c29tZXNhbHQ`: salt, randomly generated by the function
    - `RdescudvJCsgt3ub+b+dWRWJTmaaJObG`: derived hash

### login, session id, and session cookies

**session id** login randomly generate a opaque session id that carries no information and save `sid: user` key: value pair on the server.

**session cookie**: login adds the session id to session cookie and sent back to client.

**session identify**: In subsequent HTTP request, browser automatically attach session cookie as a header. Server uses the session id as a lookup key to identify the user from the `sid: user` key: value pair.

### cookie basics
Server sets the cookies and sends them to browser; browser stores the cookies and automatically attach them in HTTP requests.

**What**: a small name/value string, Examples:
HTTP response: one header row to set one cookie, each with own attributes
```
HTTP/1.1 200 OK
Content-Type: text/html; charset=utf-8
Set-Cookie: sessionId=abc123xyz; Path=/; HttpOnly; Secure; SameSite=Lax
Set-Cookie: theme=dark; Path=/; Max-Age=31536000
Set-Cookie: cart=item1%3A2%7Citem2%3A1; Path=/cart; Expires=Wed, 21 Oct 2026 07:28:00 GMT
```
HTTP request: one cookie header for all cookies
```
GET /dashboard HTTP/1.1
Host: example.com
Cookie: sessionId=abc123xyz; theme=dark
Accept: text/html
```

**path matching**: `Path=prefix` match all path with the prefix:
- `Path=/` matches all path
- `Path=/shop` matches `/shop/cart` and `/shop/x/y` but not `/store`
- ommited: the path is default to the request directory that set the cookie. For example, if the server set the cookie in response to request path `/shop/cart/checkout`, the request directory is `/shop/cart`, the parent directory that contains the path.

**sequrity**: 
- `HttpOnly`: hidden from JavaScript and XSS-based cookie theft.
- `Secure`: HTTPs-only transport
- `SameSite`: Cross-Site-Request-Forgery mitigation. 


## tutorial_middleware_in_axum.html

**What**: Middlewares twrap the handler of a route in layers like an onion
- to modify the HTTP request and response of the handler. 
- commonly used for logging, authentication, CORSm, compression, timeouts, and rate limiting. 

## tutorial_websocket_with_axum.html

**What**: allow realtime bidirectional communication between client and server
- as a result, allow realtime communication among multiple clients and one server
- upgraded from a HTTP request route

### How it works
https://www.youtube.com/watch?v=hd_d-K-jDFM

- It starts as a HTTP request and pass all HTTP checks to reach the server.

    ```
    GET /chat HTTP/1.1
    Host: example.com
    Upgrade: WebSocket
    Connection: Upgrade
    Sec-WebSocket-Key: dsafasgHIGIJH==
    Sec-VebSocket-Version: 13
    ```
- On the server, the protocol changes from HTTP to WebSocket, and send a HTTP response but keep the Tcp connection open
    ```
    HTTP/1.1 101 Switching Protocols
    Upgrae: WebSocket
    Connection: Upgrade
    Sec-webSocket-Accept: S5egdsafAAGdr=
    ```
- Hereafter WebSocket uses Tcp connection established by the HTTP request for bidirectional communication between client and server. 


## tutorial_server_side_events_with_axum.html

A SSE endpoint accepts a normal HTTP request and sends back a long-lived HTTP response where the body is a stream of bytes. Clients process the stream incrementally.

### events in a stream
An event is a few `field: value` pairs lines followed by a blank line.

```
event: tick
id: 42
data: tick #42

```

Above example lists event name (tick), last evernt id (42) and event content data (tick #42). A stream is a tream of such events.

### EventSource and SSE endpoint

Browser's Javascript API consumes SSE and opens a long-lived HTTP connection. The server streams `text/event-stream` messages over it. The connection takes actions based on what it receives.
```JavaScript
const es = new EventSource("/events");
es.onopen = fn1;
es.onerror = fn2;
es.addEventListener("my_event", fn3);
```
