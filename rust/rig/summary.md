## tutorial_rust_rig_basics.html

Basic steps:
- create HTTP client: `let client = deepseek::from_env()?;` once
- construct models from the client: `let model = client.completion(deepseek::DEEPSEEK_FLASH)`. Cheap, you can reuse the model clone or construct a new model.
- build agent, extractor, ... from the model:
    - `let agent = AgentBuilder::new(model.clone()).xxxx.build();`
    - `let extractor = ExtractorBuilder::<Invoice>::new(model.clone()).xxxx.build();`
- use agent, extractor, ...
    - `let answer = agent.prompt("what is 6 time 7").xxx.await?;`
    - `let invoice: Invoice = extractor.extract("Invoice from Acm for $12.99").await?.output;`

## tutorial_rust_rig_agenthooks.html

Conceptually, rig's agent hook is different from middleware used in http request/response.

### effect
An effect is an errand the agent asks tht outside world to run: for example, call a model, execute a tool, or search a vector store.
- Before the errand happens, rig write it down as a small piece of data -- the tool's name and argument, or the model request -- instead of hiding it inside the agent's own logic.
- That written-down data is the effect.

### hook sits at event boundaries
A run is a sequence of of model turns. Each turn prepares a request, call the model, accepts or rejects the reply, and optionally runs tools. tool calls loop back into another model turn. Hooks sit at those boudaries.

### scratchpad is minted for each run
Accessed through `ctx.scatchpad()`. It is stored in memory for a run and dropped if no clone when the run is settled.

The center of a scratchpad is a key: value pair. The key is the Id of a type, `TypeId` and the value is a value of the type but type info is erased in a `Box<dyn Entry>`.
- `TypeId`: Rust's opaque, compiler-assigned identify for a concrete type, used for runtime type checks.
- `TypeId::of::<T>()` is stable for the same type `T` within one process.


### streaming and deltas
A delta is one fragment produced by the LLM while it is still writing the reply.
- on_text_delta: text fragments
- on_reasoning_delta: reasoning fragments
- on_tool_call_delta: tool-call argument fragments

