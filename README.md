# JS SEO Regression Check — GitHub Action

A deploy can silently add `noindex`, point canonicals to the wrong host, or drop your JSON-LD, while the raw HTML still looks fine. Google notices days later. This Action checks your live pages **in raw HTML and in real Chrome** right after each deploy, and fails the job before the damage spreads.

**What it catches:** JS-injected `noindex`, `X-Robots-Tag: noindex`, robots.txt blocking everything, canonical changed by hydration, JSON-LD dropped or malformed, broken sitemap, redirect loops, TLS about to expire.

## Quick start

```yaml
# .github/workflows/seo-check.yml
on:
  deployment_status:
jobs:
  seo:
    if: github.event.deployment_status.state == 'success' && github.event.deployment.environment == 'Production'
    runs-on: ubuntu-latest
    steps:
      - uses: indexsentineladmin-spec/indexsentinel-deploy-webhook@v1
        with:
          urls: |
            https://www.example.com/
            https://www.example.com/pricing
          fail-on: high   # critical | high | medium | never
```

Use your public domain, not the deployment URL: hosts such as Vercel send `noindex` on preview URLs on purpose. The example needs a host that sends GitHub `deployment_status` events; change `Production` to the environment name your host uses. Otherwise run the step after your own deploy job.

## Inputs

| Input | Default | Description |
|---|---|---|
| `urls` | (required) | Up to 5 live URLs, space or newline separated |
| `fail-on` | `high` | Lowest severity that fails the job |
| `api-base` | `https://indexsentinelapp.com` | API base URL |

Outputs: `status` (`clean`, `incident`, `partial` if some URLs could not be checked, `skipped` if none could) and `incidents` (count at or above `fail-on`). A Markdown table is added to the job summary.

## Limits and pricing

Free: uses the public scanner (10 checks per hour per runner IP). Network errors and rate limits never fail your build.
Need every page checked every 15 minutes, Slack alerts and white-label client reports? [IndexSentinel](https://indexsentinelapp.com/?utm_source=github_action&utm_medium=readme) starts at $19/month with a 14-day free trial. For bulk one-off audits there is the [Apify actor](https://apify.com/indexsentinel/ssr-js-seo-regression-checker) at $3 per 1,000 URLs.

## Privacy

The Action sends only the URLs you list to the IndexSentinel API. No repository content, secrets or tokens are sent.

## Other option: a non-blocking webhook

Advisory, non-blocking GitHub Actions workflow that notifies **[IndexSentinel](https://indexsentinelapp.com/)** after production pushes to `main`.

Instead of stalling CI or failing builds on CDN cache warmup delays, IndexSentinel waits **90 seconds** for edge caches (Vercel, Netlify, Cloudflare) to settle, then executes **raw SSR HTML vs. headless Chromium JS-rendered DOM + open Shadow DOM** checks—so silent regressions show up early:

- Client-hydrated `<meta name="robots" content="noindex">` flips ([Next.js Noindex Monitor](https://indexsentinelapp.com/nextjs-noindex-monitor))
- Staging `X-Robots-Tag: noindex` HTTP header leaks ([X-Robots-Tag Checker](https://indexsentinelapp.com/x-robots-tag-checker))
- Dropped or malformed `application/ld+json` schema ([JSON-LD Schema Monitor](https://indexsentinelapp.com/json-ld-schema-monitor))
- Accidental `robots.txt Disallow: /` or broken XML sitemaps ([robots.txt Monitor](https://indexsentinelapp.com/robots-txt-monitor))
- Cross-domain staging canonical leaks ([Canonical Tag Checker](https://indexsentinelapp.com/canonical-tag-checker))

### Set it up

1. Test any public URL right now without signing up on the **[Free SSR vs. JS SEO Checker](https://indexsentinelapp.com/ssr-vs-js-seo-checker)**.
2. Start a free 14-day no-card **Silent Trial** at [indexsentinelapp.com/#trial](https://indexsentinelapp.com/#trial) to get your `deploy_webhook` URL.
3. Add `INDEXSENTINEL_DEPLOY_WEBHOOK` under **Repository Settings -> Secrets and variables -> Actions**.
4. Copy `.github/workflows/indexsentinel-notify.yml` into your repository.

### Optional live README Status Badge

Embed your domain's latest IndexSentinel SSR+JS status badge in any repository README:

```markdown
[![IndexSentinel SEO](https://indexsentinelapp.com/api/badge.svg?domain=yourdomain.com)](https://indexsentinelapp.com/?url=https://yourdomain.com)
```

## License

MIT, see [LICENSE](./LICENSE).
