---
title: "MCP Server & Autonomous Agent Guardrails: Preventing $500 Overnight Token Spikes"
slug: mcp-server-agent-guardrails-runaway-cost-receipt
pillar: ai-coding-economics
date: "2026-12-21"
updated: "2026-12-21"
summary: "Stop $500 agent loops with $5–$10 run caps, 20–40 request budgets, read-only MCP scopes, and a fail-closed retry circuit breaker."
verdict: "CAP BEFORE EXECUTION"
verdict_tone: save
verdict_detail: "Incremental guardrail costs below $490 break even when they replace one modeled $500 run with a $10 ceiling."
total_monthly: "$150 – $300/mo"
total_annual: "$1,800 – $3,600/yr"
setup_time: "45 min"
tags: ["mcp", "autonomous-agents", "token-costs", "guardrails"]
tool_slug: "llm-cost-calculator"
product_cta: "next-session"
receipt:
  - label: "Maximum token reservation per request"
    value: "$0.25"
  - label: "Default run budget"
    value: "$5 / 20 attempts"
  - label: "Extended run budget"
    value: "$10 / 40 attempts"
  - label: "Retry circuit"
    value: "3 consecutive failures / 2 retries"
  - label: "30 fully reserved runs per month"
    value: "$150–$300/mo"
chart:
  title: "Token spend per run: bounded versus runaway"
  subtitle: "Modeled at $0.25 per request; bounded runs stop before completing the runaway workload."
  unit: "$"
  bars:
    - label: "Default guardrails"
      sub: "20 attempts; $5 ceiling"
      value: 5
      display: "$5/run"
      tone: best
    - label: "Extended guardrails"
      sub: "40 attempts; $10 ceiling"
      value: 10
      display: "$10/run"
      tone: warn
    - label: "Runaway scenario"
      sub: "2,000 requests; no enforced ceiling"
      value: 500
      display: "$500/run"
      tone: high
faqs:
  - q: "Can an alert prevent a $500 overnight bill?"
    a: "An alert alone cannot stop requests. The modeled application controller reserves at most $5 across 20 attempts, or $10 across 40 attempts, before refusing further execution."
  - q: "Does a 20-turn SDK limit include every billable retry?"
    a: "Do not assume so. Enforce a separate budget covering every outbound model attempt, including transport retries and child-agent calls; the default policy permits 20 attempts total."
  - q: "What happens after three consecutive retryable failures?"
    a: "The circuit opens after the initial attempt and two retries. At $0.25 reserved per attempt, it retains $0.75 of budget and requires explicit review before resuming."
sources:
  - label: "Anthropic: Claude API pricing"
    url: "https://platform.claude.com/docs/en/about-claude/pricing"
    checked: "2026-12-21"
  - label: "MCP: Tools specification"
    url: "https://modelcontextprotocol.io/specification/2025-11-25/server/tools"
    checked: "2026-12-21"
  - label: "OpenAI Agents SDK: Running agents"
    url: "https://openai.github.io/openai-agents-python/running_agents/"
    checked: "2026-12-21"
  - label: "OpenAI: Troubleshooting API usage and spend limits"
    url: "https://help.openai.com/en/articles/6614457-troubleshooting-api-usage-and-spend-limits"
    checked: "2026-12-21"
---

## An MCP connection needs a spending boundary

An impressive MCP demonstration establishes that an agent can invoke a tool. Unattended operation also requires a clear answer to a harder question: what forces execution to stop?

A prompt saying “avoid unnecessary calls” cannot enforce a budget. An agent can follow its instructions, receive incomplete results, retry the same operation, and keep spending. MCP standardizes tool interaction; spending authorization belongs in the application and its credentials.

Use four independent controls: reserve money before dispatch, limit model attempts, enforce read-only tool access, and open a retry circuit after repeated failures. Each addresses a different failure mode.

## The receipt: how repeated requests reach $500

This model uses Claude Sonnet 5.5 at **$2 per million input tokens** and **$10 per million output tokens**, matching the supplied pricing baseline and the official pricing page checked on the publication date. It assumes standard global routing, uncached input, and no batch discount. [Official Claude pricing](https://platform.claude.com/docs/en/about-claude/pricing).

Define a maximum request envelope of **100,000 total billed input tokens** and **5,000 total billed output tokens**:

```text
request_cost = (input_tokens × input_rate
              + output_tokens × output_rate) / 1,000,000

maximum_request_cost
  = (100,000 × $2 + 5,000 × $10) / 1,000,000
  = $0.25

runaway scenario = 2,000 × $0.25 = $500
default ceiling =    20 × $0.25 =   $5
extended ceiling =   40 × $0.25 =  $10
```

The runaway scenario is arithmetic, not a reported incident or a throughput forecast. Whether those requests fit overnight depends on latency, concurrency, and provider limits.

The input envelope must include every billed input component: instructions, conversation history, tool definitions, tool results, and provider-added overhead. Output accounting must include any billed reasoning tokens.

| Policy | Maximum model attempts | Maximum reservation per attempt | Token spend for this scenario | Stop condition |
|---|---:|---:|---:|---|
| Runaway scenario | 2,000 modeled; no enforced limit | $0.25 | $500 | External interruption |
| Default guardrails | 20 | $0.25 | At most $5 | Attempt limit, spend limit, or circuit |
| Extended guardrails | 40 | $0.25 | At most $10 | Attempt limit, spend limit, or circuit |

These options permit different amounts of work. The bounded policies intentionally stop an unfinished task.

The frontmatter totals assume **30 fully reserved runs per planning month**: $150 for the default policy or $300 for the extended policy. Annual totals use **12 such months**, or 360 runs: $1,800–$3,600. Actual token charges can be lower.

This receipt excludes taxes, hosting, maintenance labor, and separately billed tools. It assumes an existing host and MCP operations without incremental service fees. Paid search, scraping, storage, or compute require their own reservations.

## Reserve money before sending a request

A strict application cap requires a trustworthy upper bound:

```text
settled_spend + outstanding_reservations + next_request_bound <= budget
```

Authorize the request only when that inequality holds. Checking completed usage afterward leaves room for outstanding requests to exceed the budget.

The controller must own the API credentials. Workers and MCP servers must not have another route to unrestricted model access. Otherwise, the budget gateway is optional infrastructure.

For concurrent workers, reserve funds atomically in a durable shared ledger. Child agents draw from the parent budget. Restarts reload the same run identifier and remaining allowance. If the ledger is unavailable, dispatch stops.

Provider controls add another boundary. OpenAI documents organization, project, and API-key hard spend limits, while distinguishing alerts from enforcement. Its documentation also warns that enforcement is not instantaneous and recorded spend can slightly exceed the configured amount. Verify the applicable controls for the provider you actually use. [Official spend-limit guidance](https://help.openai.com/en/articles/6614457-troubleshooting-api-usage-and-spend-limits).

## Count attempts separately from agent turns

A turn budget limits planning depth. A request budget limits outbound attempts.

The OpenAI Agents SDK supports `max_turns` and raises `MaxTurnsExceeded` when the loop would exceed it. Its documentation also explains that a single model turn can request several tools, and completed tool actions can precede a turn-limit exception. [Official agent-loop documentation](https://openai.github.io/openai-agents-python/running_agents/).

For the default policy, use a **20-turn ceiling plus a stricter total allowance of 20 model attempts**. Retries consume that allowance. Disable automatic SDK retries unless every retry passes through the same reservation mechanism.

Tool execution needs separate limits on invocation count, response size, and elapsed time. A model-turn limit cannot bound an expensive tool that runs independently.

## Enforce read-only access with credentials

MCP tools are model-controlled interfaces. Tool annotations describe behavior, but the specification requires clients to treat annotations as untrusted unless they come from trusted servers. A `readOnlyHint` is therefore insufficient authorization. [MCP tools specification](https://modelcontextprotocol.io/specification/2025-11-25/server/tools).

For unattended research or repository inspection:

- Allowlist specific server-and-tool pairs at dispatch.
- Give database connections read-only roles and restricted views.
- Mount approved filesystem paths read-only and restrict accessible directories.
- Remove generic shell execution and arbitrary HTTP requests.
- Require a separate approved workflow for writes, publishing, purchases, or deployments.

Read-only access still needs cost controls. A read can trigger a paid search or return enough text to inflate subsequent model input. Bound tool responses before they enter the conversation, and enforce the complete model-input ceiling again before dispatch.

## A runnable budget and retry controller

The following Python program demonstrates admission control without making network requests. It conservatively retains the full **$0.25 reservation for every attempt**, including failures.

Its circuit permits an initial attempt plus **two retries**, then opens after **three consecutive failures**. A successful response resets the consecutive-failure count, while the total attempt budget remains consumed.

```python
class RetryableRejected(Exception):
    """An explicitly classified rejection safe to retry."""


def bounded_run(send, cap_cents=500, max_attempts=20):
    reserved = 0
    failures = 0
    attempts = 0
    reason = "max_attempts"

    while attempts < max_attempts:
        if reserved + 25 > cap_cents:
            reason = "spend_cap"
            break

        # Reserve before every attempt, including retries.
        reserved += 25
        attempts += 1

        try:
            done = send(
                max_input_tokens=100_000,
                max_output_tokens=5_000,
            )
        except RetryableRejected:
            failures += 1
            if failures >= 3:
                reason = "circuit_open"
                break
            continue
        except Exception:
            # Acceptance or billing may be uncertain: stop.
            reason = "unknown_outcome"
            break

        failures = 0
        if done:
            reason = "complete"
            break

    return reason, reserved, attempts


def rejected(**limits):
    raise RetryableRejected()


assert bounded_run(lambda **limits: False) == (
    "max_attempts", 500, 20
)
assert bounded_run(lambda **limits: False, 1000, 40) == (
    "max_attempts", 1000, 40
)
assert bounded_run(lambda **limits: False, 500, 40) == (
    "spend_cap", 500, 20
)
assert bounded_run(rejected) == (
    "circuit_open", 75, 3
)

print("Budget and circuit assertions passed.")
```

Save it as `guardrails.py` and run `python3 guardrails.py`.

The `send` function is an adapter contract. `max_input_tokens` is a local policy parameter; the adapter must measure and enforce it. It must also map the output ceiling to the provider’s supported controls and reject requests whose billed usage cannot be bounded.

Only explicitly classified transient rejections should become `RetryableRejected`. Authentication errors, exhausted quotas, invalid requests, and unknown outcomes should stop execution. Honor provider retry delays and use bounded backoff for eligible retries.

A timeout can occur after provider acceptance. Retaining its reservation and stopping prevents an uncertain outcome from becoming an automatic replay.

This in-memory demonstration covers a single process. Production use requires durable atomic reservations, enforced request timeouts, shared child-agent accounting, and credentials isolated behind the controller.

## Leave a receipt when execution stops

Every terminal state should record the run identifier, model and price configuration, attempt count, reserved amount, actual usage when available, tool activity, and stop reason. Preserve enough state to resume reviewed work without replaying completed actions.

Budget exhaustion and an open circuit should remain terminal until explicitly reviewed. A scheduler that immediately starts the same task with a fresh allowance defeats the run cap; enforce a shared monthly allowance as well.

Treat the listed **45-minute setup time** as an initial configuration estimate for an existing application, not a production-hardening benchmark.

After the boundaries work, optimize the requests that remain. [Prompt caching architecture](/posts/prompt-caching-architecture-agent-savings/) can reduce repeated-context charges, but cheaper calls still need an execution limit.

For the next handoff, record the remaining budget and stopping condition in your session notes. If useful, [Next Session](/go/buy-next-session/) can support that handoff; spending enforcement belongs in executable controls.
