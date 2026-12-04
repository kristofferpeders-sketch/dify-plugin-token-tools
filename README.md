# Space Command Token Tools (Dify tool plugin)

Author: spacecommand · Version: 0.0.1 · Type: tool · Source: https://github.com/kristofferpeders-sketch/dify-plugin-token-tools

Three tools that call paid HTTP APIs for tokens and wallets on Base. Payment is per call in USDC on Base via x402 (v2), or with prepaid credits sent as an `X-API-Key` header.

## Tools

| Tool | Endpoint (GET) | Price | Parameter |
|---|---|---|---|
| risk_lite | https://token-risk.restockalarm.workers.dev/v1/risk-lite | $0.005 or 1 credit | `address`: ERC-20 contract on Base |
| rug_lite | https://rug-check.restockalarm.workers.dev/v1/rug-lite | $0.005 or 1 credit | `address`: ERC-20 contract on Base |
| balance_lite | https://bal-check.restockalarm.workers.dev/v1/balance-lite | $0.002 | `address`: wallet on Base |

- risk_lite: 0-100 risk score, breakdown, liquidity/holder levels, sell-simulation, tax and contract flags.
- rug_lite: pass/fail, confidence, reason and warning flags.
- balance_lite: ETH and USDC balance.

Each tool returns JSON. Failed upstream calls are not charged by the API.

## Setup

Credential `X-API-Key` (optional):
- With a key, calls are paid from its credits. The response includes `x_credits_remaining` and `x_credits_charged`.
- Without a key, or when credits run out, the tool returns the HTTP 402 payment offer (price, accepted network/asset, payTo) instead of data. This plugin does not sign x402 payments itself; use an x402 client or a credit key.
- A starter key: `GET https://token-risk.restockalarm.workers.dev/v1/starter-pack`, paid once with x402 ($0.02), returns a key with 40 credits valid 7 days (works on token-risk and rug-check).

## Privacy

The plugin sends only the address you enter, and your key if configured, to the endpoints above. The plugin stores nothing. See PRIVACY.md.

## Support

spacecommand@mail.grokbot.com

Not investment advice.
