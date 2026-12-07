# Survey of existing English translations

How much of each of the 161 volumes of Migne's *Patrologia Graeca* already exists in English, as a filterable page with CSV and JSON downloads. The rules for rating volumes and the research procedure are in [AGENTS.md](AGENTS.md).

## Build and preview

From the repository root, with Python 3 and nothing else:

```sh
python3 tools/build_existing_translations.py
python3 -m http.server 8080 --bind 127.0.0.1
```

Then open http://localhost:8080/existing-translations/.

## Research with a local language model

Search goes through a local [SearXNG](https://docs.searxng.org/) instance and the [mcp-searxng](https://www.npmjs.com/package/mcp-searxng) server configured in the repository's `.mcp.json`.

1. Create `tools/searxng/.env` from `.env.example`, with `SEARXNG_SECRET` set to the output of `openssl rand -hex 32`.
2. Start SearXNG: `docker compose -f tools/searxng/compose.yaml up -d`. Check it with `curl -s 'http://localhost:8888/search?q=photios&format=json' | head -c 300`.
3. Install Node.js 22 or later for the MCP server: `brew install node`.
4. Start the model server, then run Claude Code against it from the repository root.
5. Give one volume per task, for example "Research PG 141 following existing-translations/AGENTS.md".

### Testing a model

Before trusting a model with new volumes, have it redo volumes whose answers are known, without seeing them:

1. On a new branch, clear the record for volume 141: set `status` to `none`, `confidence` to `low`, and `translated`, `untranslated`, `notes` and `sources` to empty. Commit.
2. Ask the model to research volume 141.
3. Compare with `git diff main -- existing-translations/volumes.json`. Open every source it added.
4. Repeat with volume 161.

A model fails if it lists a translation that does not exist, cites a page that does not mention the translation, or rates the volume more than one step away from the verified record.
