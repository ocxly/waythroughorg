# memory.md

- Repo deploys to Cloudflare Worker `waythrough` (static assets only, no script).
- Config: `wrangler.jsonc`; site files live in `public/`.
- Deploy: Cloudflare Workers Builds (Git integration) runs `npx wrangler deploy` on push to the production branch.
- Alt deploy: `.github/workflows/deploy.yml` (push to `main` or manual run). Needs repo secrets `CLOUDFLARE_API_TOKEN` (Workers Scripts:Edit) and `CLOUDFLARE_ACCOUNT_ID`. Use either this OR Workers Builds, not both.
