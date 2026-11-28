# IndexSentinel Deploy Webhook (`indexsentinel-notify.yml`)

[![IndexSentinel SEO](https://indexsentinelapp.com/api/badge.svg?domain=indexsentinelapp.com)](https://indexsentinelapp.com/)

Advisory, non-blocking GitHub Actions workflow that notifies **[IndexSentinel](https://indexsentinelapp.com/)** after production pushes to `main`.

Instead of stalling CI or failing builds on CDN cache warmup delays, IndexSentinel waits **90 seconds** for edge caches (Vercel, Netlify, Cloudflare) to settle, then executes **raw SSR HTML vs. headless Chromium JS-rendered DOM + open Shadow DOM** checks—catching silent regressions before Googlebot does:

- Client-hydrated `<meta name="robots" content="noindex">` flips ([Next.js Noindex Monitor](https://indexsentinelapp.com/nextjs-noindex-monitor))
- Staging `X-Robots-Tag: noindex` HTTP header leaks ([X-Robots-Tag Checker](https://indexsentinelapp.com/x-robots-tag-checker))
- Dropped or malformed `application/ld+json` schema ([JSON-LD Schema Monitor](https://indexsentinelapp.com/json-ld-schema-monitor))
- Accidental `robots.txt Disallow: /` or broken XML sitemaps ([robots.txt Monitor](https://indexsentinelapp.com/robots-txt-monitor))
- Cross-domain staging canonical leaks ([Canonical Tag Checker](https://indexsentinelapp.com/canonical-tag-checker))

## Quick Setup (60 Seconds, Zero OAuth Permissions)

1. Test any public URL right now without signing up on the **[Free SSR vs. JS SEO Checker](https://indexsentinelapp.com/ssr-vs-js-seo-checker)**.
2. Start a free 30-day no-card **Silent Trial** at [indexsentinelapp.com/#trial](https://indexsentinelapp.com/#trial) to get your `deploy_webhook` URL.
3. Add `INDEXSENTINEL_DEPLOY_WEBHOOK` under **Repository Settings -> Secrets and variables -> Actions**.
4. Copy `.github/workflows/indexsentinel-notify.yml` into your repository.

## Optional Live README Status Badge

Embed your domain's latest IndexSentinel SSR+JS status badge in any repository README:

```markdown
[![IndexSentinel SEO](https://indexsentinelapp.com/api/badge.svg?domain=yourdomain.com)](https://indexsentinelapp.com/?url=https://yourdomain.com)
```

## License

MIT License — see [LICENSE](./LICENSE). Powered by [IndexSentinel](https://indexsentinelapp.com/).
