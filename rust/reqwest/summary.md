## tutorial_rust_reqwest.html

### client and connection pool

A client is a connection pool plus a config, reused for every rerquest. It is expensive to create a client as it involves:
- TLS initialization
- DNS resolver setup
- proxy configuration
- shared state allocation
- runtime wiring. 

Right after client is `.build()`, the connection pool is empty. A connections is added to the pool after a request is made and the response is finished. This connection can be reused later. An idle connection is removed after 90 seconds by default.

Why a connection pool? Because establishing a connection is expensive as it does:
- DNS lookup for the host
- TCP SYN/SYN-ACK/ACK
- TLS handshake verifying the cert against the trust store
- allocate socket/FD.

A connection here is a transport-level pipe between your machine and the server — a TCP socket (plus a TLS session if HTTPS) identified by endpoints like 127.0.0.1:54321 → example.com:80, not by URL path.

So `http://example.com/aaa` and `http://example.com/bbb` are two requests, not two connections. Both share the same origin (`http://example.com:80`), and the pool keys connections by origin — path doesn't matter. After `/aaa`'s response completes, its connection goes back to the pool and `/bbb` borrows it.

A connection is between client's port and host's port. The reqwest client's port is assigned by OS and is not fixed. Once such a connection is established, it is added to the pool. When a new request is made to the same host, the same connection is used, with the same client port. But if the connection in the pool is expired, a new connection will have to be established, with another client port assigned by the OS.

```rust
// create a client
let client = reqwest::Client::builder()
    .timeout(Duration::from_secs(5))
    .build();

// make a request. A connection is established and added to connection
// pool is response is successful.
let res = client.get(format!("'{base}/users/1")).send().await();
```

### RequestBuilder

#### query string 

Query string is an optional part of a URL that after `?` and before `#`. It is key=value pairs, each pair separated by `&`. Query string carries parameters to the server.

- example: `http://example.com/search?verbose=true&page=2#results` -- the query string is `verbose=true&page=2`. 
- in reqwest, query string is built with `.query(&[("verbose", "true"), ("page", "2")])`

Above http request can be constructed in reqwest with:
```rs
let mut url = reqwest::Url::parse("http://example.com/search")?;
url.set_fragment(Some("results"));  // client-side addressing within a resouces

let res = client
    .get(url)  // -> RequestBuilder
    .query(&[("verbose", "true"), ("page", "2")])  // -> RequestBuilder
    .send()
    .await?;
```

#### ohter building blocks to http request

headers:
- `.header(name, value)` to add one header
- `.headers(HeaderMap)` to add multiple headers

body:
- `.body(impl Into<Body>)`
- `.json(&value)`
- `.form(&value)`
- `.multipart(form)`

authentication
- `.basic_auth(...)`
- `bearer_auth(...)`

per-request behavior to override the client's
- `.timeout(...)`


### socket and TCP connection

One TCP connection has two socket, one on client end and one on server end. In reqwest, a socket is representd with `TcpStream`.

Here is how data moves from a client sends a request to get the response:

1. Client decides socket first: on .send() the dispatcher looks up the origin in the pool; if a live idle connection exists it reuses that socket, otherwise the OS creates a new socket and TCP (and TLS) connects it — the handshake happens before any HTTP bytes move.
2. Request = bytes on a byte stream: HTTP writes the request line, headers, blank line, and body into the client socket. A socket has no notion of "messages" — TCP just carries an ordered byte stream; HTTP framing (Content-Length, chunked encoding) tells the reader where the request/response ends.
3. Server reads and parses: the server reads bytes from its connected socket, parses the request, runs the handler (in the tutorial, respond), and writes the response bytes (status line, headers, blank line, body) into its socket.
4. Client reads the response in two stages: reqwest/hyper reads headers first, so send().await returns; the body is read from the same socket afterward when you call .text()/.json()/.bytes_stream().
5. Keep-alive reuses the socket pair: after the response body is done, that same connection (same two sockets, same 4-tuple) stays in the pool and carries the next request; the server loop reads the next request from its TcpStream. Only a close/error/timeout discards it and forces a new connectio
