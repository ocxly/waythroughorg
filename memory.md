# memory.md

- Repo deploys to Cloudflare Worker `waythrough` (static assets only, no script).
- Config: `wrangler.jsonc`; site files live in `public/`.
- Deploy: Cloudflare Workers Builds (Git integration) runs `npx wrangler deploy` on push to the production branch.
