## Plan

- inference engine: vLLM
- model selection: ~ 30 GB
- fine tuning: unsloth-studio

## Use Unsloth Studio -- spark

Unsloth Studio is a Web UI; after starting it on Spark via SSH, you can access it from your local browser.

Step 1: Install Unsloth on Spark (via SSH)
```bash
curl -fsSL https://unsloth.ai/install.sh | sh
```

Step 2: Start Studio in Headless Mode

The key is to set the admin password via environment variables, otherwise headless startup will prompt for interactive input:

```bash
UNSLOTH_STUDIO_PASSWORD='your-strong-password' unsloth studio --secure
```

`--secure` will create a free Cloudflare HTTPS tunnel and output a public URL (similar to `https://xxx.trycloudflare.com`). You can open this URL in your local browser and log in with username unsloth and the password you set.




