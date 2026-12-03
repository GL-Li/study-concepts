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
