# ECC merge

What happened to every part of [affaan-m/ECC](https://github.com/affaan-m/ECC) (MIT, commit `88e768f5966094ce7ee163d205ce61c0a566ae31`) when its useful content was merged into Ultimatum 0.5.8.

**Result:** 663 items: 382 merged, 129 already covered, 73 left out, 79 waiting for your decision.

- **merged**: the useful rules were rewritten in Ultimatum's words in the file named.
- **covered**: Ultimatum already had it in the file named; nothing was added.
- **left out**: not useful here; the reason is given.
- **user decides**: it blocks, nags, runs by itself, sends data out or spends money. It is not in the plugin.

Paths are inside `plugins/ultimatum/`. Check the table: `python3 plugins/ultimatum/tests/check_ecc_merge.py` (add `--ecc <checkout>` to compare with ECC itself).

**How it was read:** a script pulled the name, description, headings and main rules from every item, and those extracts were read. Only some items were read further. The guides condense ECC; they do not hold every example or code sample. "Covered" was checked by finding the topic in the named file, not by comparing line by line.

## Where the two disagreed

Ultimatum's rule won each time:

| ECC says | Ultimatum keeps |
|---|---|
| Use helper agents for every change | Solo by default; a helper only when it saves time |
| At least 80% test coverage | Cover by risk; follow the repo's own limit if it has one |
| Search the web and package registries before any code | Look in the project first, then the installed docs |
| Many commands and agents, one per language | A few entry points; the router loads the right guide |
| Long reports with fixed headings | Result first, short, but never hiding a failure or risk |
| Fixed prices, rates and legal numbers | Check the current official source |

## Decisions for you

Nothing here is switched on. Say yes to any you want:

1. **Hooks that block:** question gate before edits (gateguard), stop gate (delivery-gate), protected linter settings, unhealthy-server block, hookify rules.
2. **Hooks that nag or act by themselves:** compact, tmux, push, doc-file and `console.log` reminders; format and type-check after edits; desktop pop-ups.
3. **Paid or outside services:** other model vendors (multi-\*, astra-review, council-multi-model), fal.ai, VideoDB, Exa, Nutrient, Ito, x402 payments, the outside security scanner, the code-health service.
4. **Posting to social accounts:** x-api, social-publisher, short-video-distribution.
5. **Always-on or many-agent setups:** autonomous-agent-harness, agentic-os, devfleet, dmux-workflows.

## Skills (329)

| Item | Result | Where | Note |
|---|---|---|---|
| `accessibility` | covered | `skills/website/references/craft/design-review-qa/checklist-behaviour.md` | already there |
| `agent-architecture-audit` | merged | `skills/work/references/domains/llm-apps.md` |  |
| `agent-eval` | merged | `skills/work/references/domains/llm-apps.md` |  |
| `agent-harness-construction` | merged | `skills/work/references/domains/llm-apps.md` |  |
| `agent-introspection-debugging` | merged | `skills/work/references/domains/llm-apps.md` |  |
| `agent-payment-x402` | user decides | - | lets an agent pay for services with crypto |
| `agent-runtime-gateway-smoke-test` | merged | `skills/work/references/domains/llm-apps.md` |  |
| `agent-security-hardening` | merged | `skills/work/references/domains/llm-apps.md` |  |
| `agent-self-evaluation` | covered | `skills/work/references/craft/superpowers/done-claims.md` | already there |
| `agent-sort` | left out | - | ECC installer, catalogue or upkeep; no use inside Ultimatum |
| `agentic-engineering` | covered | `skills/work/references/craft/coding-discipline/checkable-goals.md` | already there |
| `agentic-os` | user decides | - | always-on agents with schedules and stored memory |
| `ai-first-engineering` | covered | `skills/work/references/craft/coding-discipline/checkable-goals.md` | already there |
| `ai-regression-testing` | merged | `skills/work/references/domains/test-upkeep.md` |  |
| `android-clean-architecture` | merged | `skills/work/references/domains/kotlin-android.md` |  |
| `angular-developer` | merged | `skills/work/references/domains/vue-angular.md` |  |
| `api-connector-builder` | merged | `skills/work/references/domains/backend-design.md` |  |
| `api-design` | merged | `skills/work/references/domains/backend-design.md` |  |
| `architecture-decision-records` | merged | `skills/work/references/domains/planning.md` |  |
| `article-writing` | merged | `skills/work/references/domains/writing-brand.md` |  |
| `automation-audit-ops` | left out | - | audits ECC-style setups; `ult doctor` and `ult budget` cover ours |
| `autonomous-agent-harness` | user decides | - | always-on agents with schedules and stored memory |
| `autonomous-loops` | merged | `skills/work/references/domains/llm-apps.md` |  |
| `backend-patterns` | merged | `skills/work/references/domains/typescript-node.md` |  |
| `benchmark` | covered | `skills/work/references/optimization-loop.md` | already there |
| `benchmark-methodology` | merged | `skills/work/references/domains/research.md` |  |
| `benchmark-optimization-loop` | covered | `skills/work/references/optimization-loop.md` | already there |
| `bengali-nlp` | merged | `skills/work/references/domains/i18n.md` |  |
| `blender-motion-state-inspection` | merged | `skills/work/references/domains/media.md` |  |
| `blueprint` | merged | `skills/work/references/domains/planning.md` |  |
| `brand-discovery` | merged | `skills/work/references/domains/writing-brand.md` |  |
| `brand-voice` | merged | `skills/work/references/domains/writing-brand.md` |  |
| `brownfield-retrospective` | merged | `skills/work/references/domains/legacy-code.md` |  |
| `browser-qa` | covered | `skills/work/references/browser-verification.md` | already there |
| `bun-runtime` | merged | `skills/work/references/domains/typescript-node.md` |  |
| `canary-watch` | merged | `skills/work/references/domains/containers-cloud.md` |  |
| `carrier-relationship-management` | merged | `skills/work/references/domains/supply-chain.md` | method kept; dated rates and legal figures replaced by "check the current source" |
| `change-impact` | merged | `skills/work/references/domains/legacy-code.md` |  |
| `cisco-ios-patterns` | merged | `skills/work/references/domains/networking.md` |  |
| `ck` | left out | - | a second memory store would compete with `ult notes`, `ult handoff` and Claude memory |
| `click-path-audit` | merged | `skills/work/references/domains/test-upkeep.md` |  |
| `clickhouse-io` | merged | `skills/work/references/domains/databases.md` |  |
| `code-tour` | covered | `skills/work/references/code-map.md` | already there |
| `codebase-onboarding` | merged | `skills/work/references/domains/legacy-code.md` |  |
| `codehealth-mcp` | user decides | - | needs a third-party code-analysis service |
| `coding-standards` | covered | `skills/work/references/craft/coding-discipline/surgical-diff.md` | already there |
| `competitive-platform-analysis` | merged | `skills/work/references/domains/research.md` |  |
| `competitive-report-structure` | merged | `skills/work/references/domains/research.md` |  |
| `compose-multiplatform-patterns` | merged | `skills/work/references/domains/kotlin-android.md` |  |
| `config-gc` | left out | - | deletes files in other tools' settings; Ultimatum leaves global config alone |
| `config-health` | left out | - | ECC installer, catalogue or upkeep; no use inside Ultimatum |
| `configure-ecc` | left out | - | ECC installer, catalogue or upkeep; no use inside Ultimatum |
| `connections-optimizer` | merged | `skills/work/references/domains/business-ops.md` |  |
| `content-engine` | merged | `skills/work/references/domains/writing-brand.md` |  |
| `content-hash-cache-pattern` | merged | `skills/work/references/domains/backend-design.md` |  |
| `context-and-decisions` | merged | `skills/work/references/domains/planning.md` |  |
| `context-budget` | covered | `skills/work/references/context-efficiency.md` | already there |
| `continuous-agent-loop` | merged | `skills/work/references/domains/llm-apps.md` |  |
| `continuous-learning` | left out | - | Ultimatum has `ult learn` (local, no background model) |
| `continuous-learning-v2` | left out | - | Ultimatum has `ult learn` (local, no background model) |
| `contract-first` | merged | `skills/work/references/domains/backend-design.md` |  |
| `conventional-commit-review` | covered | `skills/work/references/craft/caveman/terse-artifacts.md` | already there |
| `cost-aware-llm-pipeline` | merged | `skills/work/references/domains/llm-apps.md` |  |
| `cost-tracking` | covered | `scripts/ultlib/usage.py` | already there |
| `council` | merged | `skills/work/references/domains/planning.md` |  |
| `council-multi-model` | user decides | - | sends the question to other model vendors |
| `counterparty-channel-discipline` | merged | `skills/work/references/domains/llm-apps.md` |  |
| `cpp-coding-standards` | merged | `skills/work/references/domains/cpp.md` |  |
| `cpp-testing` | merged | `skills/work/references/domains/cpp.md` |  |
| `crosspost` | merged | `skills/work/references/domains/writing-brand.md` |  |
| `csharp-testing` | merged | `skills/work/references/domains/dotnet.md` |  |
| `customer-billing-ops` | merged | `skills/work/references/domains/business-ops.md` |  |
| `customs-trade-compliance` | merged | `skills/work/references/domains/supply-chain.md` | method kept; dated rates and legal figures replaced by "check the current source" |
| `dart-flutter-patterns` | merged | `skills/work/references/domains/flutter-dart.md` |  |
| `dashboard-builder` | merged | `skills/work/references/domains/containers-cloud.md` |  |
| `data-scraper-agent` | merged | `skills/work/references/domains/research.md` |  |
| `data-throughput-accelerator` | merged | `skills/work/references/domains/databases.md` |  |
| `database-migrations` | covered | `skills/work/references/data-and-infra.md` | already there |
| `deep-research` | merged | `skills/work/references/domains/research.md` |  |
| `deepseek-harness-setup` | left out | - | setup for one other agent product |
| `defi-amm-security` | merged | `skills/work/references/domains/web3.md` |  |
| `delivery-gate` | user decides | - | a stop hook that blocks finishing |
| `deployment-patterns` | merged | `skills/work/references/domains/containers-cloud.md` |  |
| `design-system` | covered | `skills/website/references/craft/ui-ux-pro-max/token-architecture.md` | already there |
| `dev-team` | merged | `skills/work/references/domains/planning.md` | kept as viewpoints in one session; no role-play team |
| `devfleet` | user decides | - | starts many parallel agents; costs tokens and needs extra tools |
| `django-celery` | merged | `skills/work/references/domains/python.md` |  |
| `django-patterns` | merged | `skills/work/references/domains/python.md` |  |
| `django-security` | merged | `skills/work/references/domains/python.md` |  |
| `django-tdd` | merged | `skills/work/references/domains/python.md` |  |
| `django-verification` | merged | `skills/work/references/domains/python.md` |  |
| `dmux-workflows` | user decides | - | starts many parallel agents; costs tokens and needs extra tools |
| `docker-patterns` | merged | `skills/work/references/domains/containers-cloud.md` |  |
| `docs-governance` | merged | `skills/work/references/domains/legacy-code.md` |  |
| `documentation-lookup` | covered | `skills/work/references/integrations.md` | already there |
| `dotnet-patterns` | merged | `skills/work/references/domains/dotnet.md` |  |
| `dynamic-workflow-mode` | covered | `skills/work/references/orchestration.md` | already there |
| `e2e-testing` | merged | `skills/work/references/domains/test-upkeep.md` |  |
| `ecc-contribution-review` | left out | - | ECC installer, catalogue or upkeep; no use inside Ultimatum |
| `ecc-guide` | left out | - | ECC installer, catalogue or upkeep; no use inside Ultimatum |
| `ecc-recipes` | left out | - | ECC installer, catalogue or upkeep; no use inside Ultimatum |
| `ecc-tools-cost-audit` | left out | - | ECC installer, catalogue or upkeep; no use inside Ultimatum |
| `email-ops` | merged | `skills/work/references/domains/business-ops.md` |  |
| `energy-procurement` | merged | `skills/work/references/domains/supply-chain.md` | method kept; dated rates and legal figures replaced by "check the current source" |
| `enterprise-agent-ops` | merged | `skills/work/references/domains/llm-apps.md` |  |
| `error-handling` | merged | `skills/work/references/domains/backend-design.md` |  |
| `esign-field-placement` | merged | `skills/work/references/domains/business-ops.md` |  |
| `eval-harness` | merged | `skills/work/references/domains/llm-apps.md` |  |
| `evm-token-decimals` | merged | `skills/work/references/domains/web3.md` |  |
| `exa-search` | user decides | - | paid search service; sends queries out |
| `fal-ai-media` | user decides | - | paid image, video and voice generation |
| `fastapi-patterns` | merged | `skills/work/references/domains/python.md` |  |
| `finance-billing-ops` | merged | `skills/work/references/domains/business-ops.md` |  |
| `flox-environments` | merged | `skills/work/references/domains/containers-cloud.md` |  |
| `flutter-dart-code-review` | merged | `skills/work/references/domains/flutter-dart.md` |  |
| `foundation-models-on-device` | merged | `skills/work/references/domains/swift-apple.md` |  |
| `frontend-a11y` | covered | `skills/website/references/craft/design-review-qa/checklist-behaviour.md` | already there |
| `frontend-design-direction` | covered | `skills/website/references/craft/hallmark/direction.md` | already there |
| `frontend-patterns` | covered | `skills/work/references/react.md` | already there |
| `frontend-slides` | covered | `skills/website/references/craft/decks/build.md` | already there |
| `fsharp-testing` | merged | `skills/work/references/domains/dotnet.md` |  |
| `gan-style-harness` | merged | `skills/work/references/domains/llm-apps.md` | kept the rule that the builder does not grade its own work; the paid multi-agent loop is not automatic |
| `gateguard` | user decides | - | blocks the first edit of each file until questions are answered |
| `generating-python-installer` | merged | `skills/work/references/domains/python.md` |  |
| `git-workflow` | covered | `skills/work/references/craft/superpowers/branch-close.md` | already there |
| `github-ops` | covered | `skills/work/references/ship.md` | already there |
| `godot-patterns` | merged | `skills/work/references/domains/godot.md` |  |
| `godot-testing` | merged | `skills/work/references/domains/godot.md` |  |
| `golang-patterns` | merged | `skills/work/references/domains/go.md` |  |
| `golang-testing` | merged | `skills/work/references/domains/go.md` |  |
| `google-workspace-ops` | merged | `skills/work/references/domains/business-ops.md` |  |
| `growth-log` | merged | `skills/work/references/domains/writing-brand.md` |  |
| `healthcare-cdss-patterns` | merged | `skills/work/references/domains/healthcare.md` |  |
| `healthcare-emr-patterns` | merged | `skills/work/references/domains/healthcare.md` |  |
| `healthcare-eval-harness` | merged | `skills/work/references/domains/healthcare.md` |  |
| `healthcare-phi-compliance` | merged | `skills/work/references/domains/healthcare.md` |  |
| `hermes-imports` | left out | - | setup for one other agent product |
| `hexagonal-architecture` | merged | `skills/work/references/domains/backend-design.md` |  |
| `hipaa-compliance` | merged | `skills/work/references/domains/healthcare.md` |  |
| `homelab-network-readiness` | merged | `skills/work/references/domains/networking.md` |  |
| `homelab-network-setup` | merged | `skills/work/references/domains/networking.md` |  |
| `homelab-pihole-dns` | merged | `skills/work/references/domains/networking.md` |  |
| `homelab-vlan-segmentation` | merged | `skills/work/references/domains/networking.md` |  |
| `homelab-wireguard-vpn` | merged | `skills/work/references/domains/networking.md` |  |
| `hookify-rules` | user decides | - | user-written blocking or nagging rules |
| `i18n-sync` | merged | `skills/work/references/domains/i18n.md` |  |
| `inherit-legacy-style` | merged | `skills/work/references/domains/legacy-code.md` |  |
| `intent-driven-development` | merged | `skills/work/references/domains/planning.md` |  |
| `inventory-demand-planning` | merged | `skills/work/references/domains/supply-chain.md` | method kept; dated rates and legal figures replaced by "check the current source" |
| `investor-materials` | merged | `skills/work/references/domains/business-ops.md` |  |
| `investor-outreach` | merged | `skills/work/references/domains/business-ops.md` |  |
| `ios-icon-gen` | merged | `skills/work/references/domains/swift-apple.md` |  |
| `issue-review` | merged | `skills/work/references/domains/legacy-code.md` |  |
| `iterative-retrieval` | covered | `skills/work/references/context-efficiency.md` | already there |
| `ito-baskets` | user decides | - | front end to one paid provider |
| `ito-compute` | user decides | - | front end to one paid provider |
| `ito-inference` | user decides | - | front end to one paid provider |
| `ito-training` | user decides | - | front end to one paid provider |
| `java-coding-standards` | merged | `skills/work/references/domains/jvm.md` |  |
| `jira-integration` | merged | `skills/work/references/domains/business-ops.md` |  |
| `jpa-patterns` | merged | `skills/work/references/domains/jvm.md` |  |
| `knowledge-ops` | merged | `skills/work/references/domains/business-ops.md` |  |
| `kotlin-coroutines-flows` | merged | `skills/work/references/domains/kotlin-android.md` |  |
| `kotlin-exposed-patterns` | merged | `skills/work/references/domains/kotlin-android.md` |  |
| `kotlin-ktor-patterns` | merged | `skills/work/references/domains/kotlin-android.md` |  |
| `kotlin-patterns` | merged | `skills/work/references/domains/kotlin-android.md` |  |
| `kotlin-testing` | merged | `skills/work/references/domains/kotlin-android.md` |  |
| `kubernetes-patterns` | merged | `skills/work/references/domains/containers-cloud.md` |  |
| `laravel-patterns` | merged | `skills/work/references/domains/php-laravel.md` |  |
| `laravel-plugin-discovery` | merged | `skills/work/references/domains/php-laravel.md` | selection rules only; its outside search service is not used |
| `laravel-security` | merged | `skills/work/references/domains/php-laravel.md` |  |
| `laravel-tdd` | merged | `skills/work/references/domains/php-laravel.md` |  |
| `laravel-verification` | merged | `skills/work/references/domains/php-laravel.md` |  |
| `latency-critical-systems` | merged | `skills/work/references/domains/backend-design.md` |  |
| `lead-intelligence` | merged | `skills/work/references/domains/business-ops.md` |  |
| `leanrea` | merged | `skills/work/references/domains/desktop.md` | behaviour study of owned software only |
| `liquid-glass-design` | merged | `skills/work/references/domains/swift-apple.md` |  |
| `living-docs-governance` | merged | `skills/work/references/domains/legacy-code.md` |  |
| `llm-trading-agent-security` | merged | `skills/work/references/domains/web3.md` | signing safety only; no trading |
| `logistics-exception-management` | merged | `skills/work/references/domains/supply-chain.md` | method kept; dated rates and legal figures replaced by "check the current source" |
| `loop-design-check` | merged | `skills/work/references/domains/llm-apps.md` |  |
| `mailtrap-email-integration` | merged | `skills/work/references/domains/backend-design.md` |  |
| `make-interfaces-feel-better` | covered | `skills/website/references/craft/emil-motion/ui-details.md` | already there |
| `manim-video` | merged | `skills/work/references/domains/media.md` |  |
| `market-research` | merged | `skills/work/references/domains/research.md` |  |
| `marketing-campaign` | merged | `skills/work/references/domains/writing-brand.md` | with the website skill marketing guides |
| `master-agreement-generator` | merged | `skills/work/references/domains/business-ops.md` |  |
| `mcp-dependency-review` | merged | `skills/work/references/domains/llm-apps.md` |  |
| `mcp-server-patterns` | covered | `skills/work/references/mcp-build.md` | already there |
| `messages-ops` | merged | `skills/work/references/domains/business-ops.md` |  |
| `metric-reconciliation` | merged | `skills/work/references/domains/research.md` |  |
| `ml-adoption-playbook` | merged | `skills/work/references/domains/ml.md` |  |
| `mle-workflow` | merged | `skills/work/references/domains/ml.md` |  |
| `module-governance` | merged | `skills/work/references/domains/legacy-code.md` |  |
| `module-regression` | merged | `skills/work/references/domains/legacy-code.md` |  |
| `motion-advanced` | covered | `skills/website/references/craft/emil-motion/gestures.md` | already there |
| `motion-foundations` | covered | `skills/website/references/craft/emil-motion/easing-and-duration.md` | already there |
| `motion-patterns` | covered | `skills/website/references/craft/web-motion/motion-recipes.md` | already there |
| `mybatis-patterns` | merged | `skills/work/references/domains/jvm.md` |  |
| `mysql-patterns` | merged | `skills/work/references/domains/databases.md` |  |
| `nanoclaw-repl` | left out | - | setup for one other agent product |
| `nasiko-control-plane` | left out | - | setup for one other agent product |
| `nestjs-patterns` | merged | `skills/work/references/domains/typescript-node.md` |  |
| `netmiko-ssh-automation` | merged | `skills/work/references/domains/networking.md` |  |
| `network-bgp-diagnostics` | merged | `skills/work/references/domains/networking.md` |  |
| `network-config-validation` | merged | `skills/work/references/domains/networking.md` |  |
| `network-interface-health` | merged | `skills/work/references/domains/networking.md` |  |
| `nextjs-turbopack` | merged | `skills/work/references/domains/typescript-node.md` |  |
| `nodejs-keccak256` | merged | `skills/work/references/domains/web3.md` |  |
| `nutrient-document-processing` | user decides | - | uploads documents to an outside service |
| `nuxt4-patterns` | merged | `skills/work/references/domains/vue-angular.md` |  |
| `openclaw-persona-forge` | left out | - | setup for one other agent product |
| `opensource-pipeline` | merged | `skills/work/references/domains/open-source-release.md` |  |
| `operator-approval-loop` | merged | `skills/work/references/domains/llm-apps.md` |  |
| `orch-add-feature` | covered | `skills/work/references/feature-planning.md` | already there |
| `orch-build-mvp` | covered | `skills/work/references/feature-planning.md` | already there |
| `orch-change-feature` | covered | `skills/work/references/feature-planning.md` | already there |
| `orch-fix-defect` | covered | `skills/work/references/debugging.md` | already there |
| `orch-pipeline` | covered | `skills/work/references/feature-planning.md` | already there |
| `orch-refine-code` | covered | `skills/work/references/craft/coding-discipline/smallest-change.md` | already there |
| `osint-investigation` | merged | `skills/work/references/domains/research.md` |  |
| `parallel-execution-optimizer` | covered | `skills/work/references/orchestration.md` | already there |
| `perl-patterns` | merged | `skills/work/references/domains/perl.md` |  |
| `perl-security` | merged | `skills/work/references/domains/perl.md` |  |
| `perl-testing` | merged | `skills/work/references/domains/perl.md` |  |
| `plan-canvas` | left out | - | needs ECC's own local web app and session hooks |
| `plan-orchestrate` | covered | `skills/work/references/orchestration.md` | already there |
| `plankton-code-quality` | user decides | - | formats and calls a paid model on every write |
| `platform-factory` | merged | `skills/work/references/domains/containers-cloud.md` |  |
| `postgres-patterns` | merged | `skills/work/references/domains/databases.md` |  |
| `prediction-market-oracle-research` | merged | `skills/work/references/domains/research.md` | explain and report only; no picks or orders |
| `prediction-market-risk-review` | merged | `skills/work/references/domains/research.md` | explain and report only; no picks or orders |
| `prisma-patterns` | merged | `skills/work/references/domains/typescript-node.md` |  |
| `product-capability` | merged | `skills/work/references/domains/planning.md` |  |
| `product-lens` | merged | `skills/work/references/domains/planning.md` |  |
| `production-audit` | covered | `skills/work/references/release.md` | already there |
| `production-scheduling` | merged | `skills/work/references/domains/supply-chain.md` | method kept; dated rates and legal figures replaced by "check the current source" |
| `project-flow-ops` | merged | `skills/work/references/domains/business-ops.md` |  |
| `prompt-caching-strategy` | merged | `skills/work/references/domains/llm-apps.md` |  |
| `prompt-optimizer` | covered | `skills/work/references/craft/frontend-budget/vague-requests.md` | already there |
| `python-patterns` | merged | `skills/work/references/domains/python.md` |  |
| `python-testing` | merged | `skills/work/references/domains/python.md` |  |
| `pytorch-patterns` | merged | `skills/work/references/domains/ml.md` |  |
| `quality-nonconformance` | merged | `skills/work/references/domains/supply-chain.md` | method kept; dated rates and legal figures replaced by "check the current source" |
| `quarkus-patterns` | merged | `skills/work/references/domains/jvm.md` |  |
| `quarkus-security` | merged | `skills/work/references/domains/jvm.md` |  |
| `quarkus-tdd` | merged | `skills/work/references/domains/jvm.md` |  |
| `quarkus-verification` | merged | `skills/work/references/domains/jvm.md` |  |
| `rails-patterns` | merged | `skills/work/references/domains/ruby-rails.md` |  |
| `rails-security` | merged | `skills/work/references/domains/ruby-rails.md` |  |
| `ralphinho-rfc-pipeline` | covered | `skills/work/references/orchestration.md` | already there |
| `react-native-patterns` | merged | `skills/work/references/domains/react-native.md` |  |
| `react-patterns` | covered | `skills/work/references/react.md` | already there |
| `react-performance` | covered | `skills/work/references/craft/react-performance/worked-fixes.md` | already there |
| `react-testing` | covered | `skills/work/references/react.md` | already there |
| `recsys-pipeline-architect` | merged | `skills/work/references/domains/backend-design.md` |  |
| `recursive-decision-ledger` | left out | - | many-round decision log; the one-page decision record is enough |
| `redis-patterns` | merged | `skills/work/references/domains/databases.md` |  |
| `regex-vs-llm-structured-text` | merged | `skills/work/references/domains/llm-apps.md` |  |
| `remotion-video-creation` | merged | `skills/work/references/domains/media.md` |  |
| `repo-scan` | left out | - | ECC installer, catalogue or upkeep; no use inside Ultimatum |
| `research-ops` | merged | `skills/work/references/domains/research.md` |  |
| `returns-reverse-logistics` | merged | `skills/work/references/domains/supply-chain.md` | method kept; dated rates and legal figures replaced by "check the current source" |
| `roundhouse-x402` | user decides | - | lets an agent pay for services with crypto |
| `rules-distill` | left out | - | ECC installer, catalogue or upkeep; no use inside Ultimatum |
| `rust-patterns` | merged | `skills/work/references/domains/rust.md` |  |
| `rust-testing` | merged | `skills/work/references/domains/rust.md` |  |
| `safety-guard` | covered | `skills/work/references/craft/gstack-eng/safety-modes.md` | already there |
| `santa-method` | covered | `skills/work/references/craft/superpowers/review-rounds.md` | already there |
| `scientific-db-openalex-database` | merged | `skills/work/references/domains/research.md` |  |
| `scientific-db-pubmed-database` | merged | `skills/work/references/domains/research.md` |  |
| `scientific-db-uspto-database` | merged | `skills/work/references/domains/research.md` |  |
| `scientific-pkg-gget` | merged | `skills/work/references/domains/research.md` |  |
| `scientific-thinking-literature-review` | merged | `skills/work/references/domains/research.md` |  |
| `scientific-thinking-scholar-evaluation` | merged | `skills/work/references/domains/research.md` |  |
| `search-first` | covered | `skills/work/references/discovery.md` | already there |
| `security-bounty-hunter` | covered | `skills/work/references/security/full-audit.md` | already there |
| `security-review` | covered | `skills/work/references/security/change-review.md` | already there |
| `security-scan` | user decides | - | downloads and runs an outside scanner |
| `seo` | covered | `skills/website/references/craft/marketing/search.md` | already there |
| `short-video-distribution` | user decides | - | posts to social accounts through outside services |
| `skill-comply` | covered | `skills/work/references/skill-evaluation.md` | already there |
| `skill-host-compat` | left out | - | ECC installer, catalogue or upkeep; no use inside Ultimatum |
| `skill-scout` | covered | `skills/work/references/skill-author.md` | already there |
| `skill-stocktake` | covered | `skills/work/references/skill-author.md` | already there |
| `social-graph-ranker` | merged | `skills/work/references/domains/business-ops.md` |  |
| `social-publisher` | user decides | - | posts to social accounts through outside services |
| `springboot-patterns` | merged | `skills/work/references/domains/jvm.md` |  |
| `springboot-security` | merged | `skills/work/references/domains/jvm.md` |  |
| `springboot-tdd` | merged | `skills/work/references/domains/jvm.md` |  |
| `springboot-verification` | merged | `skills/work/references/domains/jvm.md` |  |
| `story-lifecycle` | covered | `skills/work/references/craft/mattpocock/spec-and-tickets.md` | already there |
| `strategic-compact` | covered | `skills/work/references/context-efficiency.md` | already there |
| `swift-actor-persistence` | merged | `skills/work/references/domains/swift-apple.md` |  |
| `swift-concurrency-6-2` | merged | `skills/work/references/domains/swift-apple.md` |  |
| `swift-protocol-di-testing` | merged | `skills/work/references/domains/swift-apple.md` |  |
| `swiftui-patterns` | merged | `skills/work/references/domains/swift-apple.md` |  |
| `taste` | merged | `skills/work/references/domains/media.md` |  |
| `taste-application` | merged | `skills/work/references/domains/media.md` |  |
| `taste-distillation` | merged | `skills/work/references/domains/media.md` |  |
| `tasteforge-video` | merged | `skills/work/references/domains/media.md` | local method only; its paid generation is not used |
| `tdd-workflow` | covered | `skills/work/references/tdd.md` | already there |
| `team-agent-orchestration` | covered | `skills/work/references/orchestration.md` | already there |
| `team-builder` | left out | - | picker for ECC's agent list |
| `terminal-opener` | merged | `skills/work/references/domains/desktop.md` |  |
| `terminal-ops` | covered | `skills/work/SKILL.md` | already there |
| `terraform-patterns` | covered | `skills/work/references/data-and-infra.md` | already there |
| `test-collaboration` | merged | `skills/work/references/domains/test-upkeep.md` |  |
| `tinystruct-patterns` | merged | `skills/work/references/domains/jvm.md` |  |
| `token-budget-advisor` | covered | `shared/defaults.md` | already there |
| `token-card` | user decides | - | loads an outside page to draw a share image |
| `typescript-patterns` | merged | `skills/work/references/domains/typescript-node.md` |  |
| `ui-canvas` | left out | - | needs ECC's own local web app and session hooks |
| `ui-demo` | merged | `skills/work/references/domains/media.md` |  |
| `ui-to-vue` | merged | `skills/work/references/domains/vue-angular.md` | method only; its uploader needs an outside API key |
| `uncloud` | merged | `skills/work/references/domains/containers-cloud.md` |  |
| `unified-memory` | left out | - | a second memory store would compete with `ult notes`, `ult handoff` and Claude memory |
| `unified-notifications-ops` | merged | `skills/work/references/domains/business-ops.md` |  |
| `verification-loop` | covered | `skills/work/references/craft/superpowers/done-claims.md` | already there |
| `video-editing` | merged | `skills/work/references/domains/media.md` |  |
| `videodb` | user decides | - | uploads video to a paid service |
| `visa-doc-translate` | merged | `skills/work/references/domains/business-ops.md` |  |
| `vite-patterns` | merged | `skills/work/references/domains/typescript-node.md` |  |
| `vue-patterns` | merged | `skills/work/references/domains/vue-angular.md` |  |
| `web-perimeter-owasp-2025-audit` | merged | `skills/work/references/domains/containers-cloud.md` | passive checks on your own domain |
| `windows-desktop-e2e` | merged | `skills/work/references/domains/desktop.md` |  |
| `workspace-surface-audit` | left out | - | audits ECC-style setups; `ult doctor` and `ult budget` cover ours |
| `x-api` | user decides | - | posts to social accounts through outside services |
| `yoruba-localization-testing` | merged | `skills/work/references/domains/i18n.md` |  |

## Agents (72)

| Item | Result | Where | Note |
|---|---|---|---|
| `a11y-architect` | covered | `skills/website/references/craft/design-review-qa/checklist-behaviour.md` | already there |
| `agent-evaluator` | covered | `skills/work/references/craft/superpowers/done-claims.md` | already there |
| `architect` | covered | `skills/work/references/architecture.md` | already there |
| `bengali-reviewer` | merged | `skills/work/references/domains/i18n.md` | checklist folded in; no separate agent |
| `build-error-resolver` | covered | `skills/work/references/debugging.md` | already there |
| `chief-of-staff` | merged | `skills/work/references/domains/business-ops.md` | checklist folded in; no separate agent |
| `code-architect` | covered | `skills/work/references/architecture.md` | already there |
| `code-explorer` | covered | `agents/scout.md` | already there |
| `code-reviewer` | covered | `agents/reviewer.md` | already there |
| `code-simplifier` | covered | `skills/work/references/craft/coding-discipline/smallest-change.md` | already there |
| `comment-analyzer` | merged | `skills/work/references/domains/legacy-code.md` | checklist folded in; no separate agent |
| `commit-reviewer` | covered | `skills/work/references/craft/caveman/terse-artifacts.md` | already there |
| `conversation-analyzer` | user decides | - | only feeds the hookify blocking rules |
| `cpp-build-resolver` | merged | `skills/work/references/domains/cpp.md` | checklist folded in; no separate agent |
| `cpp-reviewer` | merged | `skills/work/references/domains/cpp.md` | checklist folded in; no separate agent |
| `csharp-reviewer` | merged | `skills/work/references/domains/dotnet.md` | checklist folded in; no separate agent |
| `dart-build-resolver` | merged | `skills/work/references/domains/flutter-dart.md` | checklist folded in; no separate agent |
| `database-reviewer` | merged | `skills/work/references/domains/databases.md` | checklist folded in; no separate agent |
| `django-build-resolver` | merged | `skills/work/references/domains/python.md` | checklist folded in; no separate agent |
| `django-reviewer` | merged | `skills/work/references/domains/python.md` | checklist folded in; no separate agent |
| `doc-updater` | merged | `skills/work/references/domains/legacy-code.md` | checklist folded in; no separate agent |
| `docs-lookup` | covered | `skills/work/references/integrations.md` | already there |
| `e2e-runner` | covered | `skills/work/references/browser-verification.md` | already there |
| `fastapi-reviewer` | merged | `skills/work/references/domains/python.md` | checklist folded in; no separate agent |
| `flutter-reviewer` | merged | `skills/work/references/domains/flutter-dart.md` | checklist folded in; no separate agent |
| `fsharp-reviewer` | merged | `skills/work/references/domains/dotnet.md` | checklist folded in; no separate agent |
| `gan-evaluator` | merged | `skills/work/references/domains/llm-apps.md` | checklist folded in; no separate agent |
| `gan-generator` | merged | `skills/work/references/domains/llm-apps.md` | checklist folded in; no separate agent |
| `gan-planner` | merged | `skills/work/references/domains/llm-apps.md` | checklist folded in; no separate agent |
| `gdscript-reviewer` | merged | `skills/work/references/domains/godot.md` | checklist folded in; no separate agent |
| `go-build-resolver` | merged | `skills/work/references/domains/go.md` | checklist folded in; no separate agent |
| `go-reviewer` | merged | `skills/work/references/domains/go.md` | checklist folded in; no separate agent |
| `harmonyos-app-resolver` | merged | `skills/work/references/domains/harmonyos.md` | checklist folded in; no separate agent |
| `harness-optimizer` | left out | - | tunes ECC's own harness; `ult eval` and self-improvement cover ours |
| `healthcare-reviewer` | merged | `skills/work/references/domains/healthcare.md` | checklist folded in; no separate agent |
| `homelab-architect` | merged | `skills/work/references/domains/networking.md` | checklist folded in; no separate agent |
| `java-build-resolver` | merged | `skills/work/references/domains/jvm.md` | checklist folded in; no separate agent |
| `java-reviewer` | merged | `skills/work/references/domains/jvm.md` | checklist folded in; no separate agent |
| `kotlin-build-resolver` | merged | `skills/work/references/domains/kotlin-android.md` | checklist folded in; no separate agent |
| `kotlin-reviewer` | merged | `skills/work/references/domains/kotlin-android.md` | checklist folded in; no separate agent |
| `loop-operator` | merged | `skills/work/references/domains/llm-apps.md` | checklist folded in; no separate agent |
| `marketing-agent` | merged | `skills/work/references/domains/writing-brand.md` | checklist folded in; no separate agent |
| `mle-reviewer` | merged | `skills/work/references/domains/ml.md` | checklist folded in; no separate agent |
| `network-architect` | merged | `skills/work/references/domains/networking.md` | checklist folded in; no separate agent |
| `network-config-reviewer` | merged | `skills/work/references/domains/networking.md` | checklist folded in; no separate agent |
| `network-troubleshooter` | merged | `skills/work/references/domains/networking.md` | checklist folded in; no separate agent |
| `opensource-forker` | merged | `skills/work/references/domains/open-source-release.md` | checklist folded in; no separate agent |
| `opensource-packager` | merged | `skills/work/references/domains/open-source-release.md` | checklist folded in; no separate agent |
| `opensource-sanitizer` | merged | `skills/work/references/domains/open-source-release.md` | checklist folded in; no separate agent |
| `performance-optimizer` | covered | `skills/work/references/optimization-loop.md` | already there |
| `php-reviewer` | merged | `skills/work/references/domains/php-laravel.md` | checklist folded in; no separate agent |
| `planner` | covered | `skills/work/references/feature-planning.md` | already there |
| `pr-test-analyzer` | merged | `skills/work/references/domains/test-upkeep.md` | checklist folded in; no separate agent |
| `python-reviewer` | merged | `skills/work/references/domains/python.md` | checklist folded in; no separate agent |
| `pytorch-build-resolver` | merged | `skills/work/references/domains/ml.md` | checklist folded in; no separate agent |
| `rag-pipeline-reviewer` | merged | `skills/work/references/domains/llm-apps.md` | checklist folded in; no separate agent |
| `react-build-resolver` | covered | `skills/work/references/react.md` | already there |
| `react-reviewer` | covered | `skills/work/references/react.md` | already there |
| `refactor-cleaner` | merged | `skills/work/references/domains/legacy-code.md` | checklist folded in; no separate agent |
| `ruby-reviewer` | merged | `skills/work/references/domains/ruby-rails.md` | checklist folded in; no separate agent |
| `rust-build-resolver` | merged | `skills/work/references/domains/rust.md` | checklist folded in; no separate agent |
| `rust-reviewer` | merged | `skills/work/references/domains/rust.md` | checklist folded in; no separate agent |
| `security-reviewer` | covered | `agents/security-hunter.md` | already there |
| `seo-specialist` | covered | `skills/website/references/craft/marketing/search.md` | already there |
| `silent-failure-hunter` | merged | `skills/work/references/domains/backend-design.md` | checklist folded in; no separate agent |
| `spec-miner` | merged | `skills/work/references/domains/legacy-code.md` | checklist folded in; no separate agent |
| `swift-build-resolver` | merged | `skills/work/references/domains/swift-apple.md` | checklist folded in; no separate agent |
| `swift-reviewer` | merged | `skills/work/references/domains/swift-apple.md` | checklist folded in; no separate agent |
| `tdd-guide` | covered | `skills/work/references/tdd.md` | already there |
| `type-design-analyzer` | covered | `skills/work/references/craft/mattpocock/typescript-habits.md` | already there |
| `typescript-reviewer` | merged | `skills/work/references/domains/typescript-node.md` | checklist folded in; no separate agent |
| `vue-reviewer` | merged | `skills/work/references/domains/vue-angular.md` | checklist folded in; no separate agent |

## Commands (99)

| Item | Result | Where | Note |
|---|---|---|---|
| `aside` | covered | `skills/work/SKILL.md` | already there |
| `astra-review` | user decides | - | sends code to other model vendors; costs money |
| `auto-update` | left out | - | ECC installer, catalogue or upkeep |
| `build-fix` | covered | `skills/work/references/debugging.md` | already there |
| `checkpoint` | covered | `skills/work/references/handoff.md` | already there |
| `code-review` | covered | `skills/review/SKILL.md` | already there |
| `cost-report` | covered | `scripts/ultlib/usage.py` | already there |
| `cpp-build` | merged | `skills/work/references/domains/cpp.md` | reached by asking in plain words; no extra command |
| `cpp-review` | merged | `skills/work/references/domains/cpp.md` | reached by asking in plain words; no extra command |
| `cpp-test` | merged | `skills/work/references/domains/cpp.md` | reached by asking in plain words; no extra command |
| `ecc-guide` | left out | - | ECC installer, catalogue or upkeep |
| `epic-claim` | left out | - | writes to shared GitHub issues through ECC scripts; `ult board` tracks big work |
| `epic-decompose` | left out | - | writes to shared GitHub issues through ECC scripts; `ult board` tracks big work |
| `epic-publish` | left out | - | writes to shared GitHub issues through ECC scripts; `ult board` tracks big work |
| `epic-review` | left out | - | writes to shared GitHub issues through ECC scripts; `ult board` tracks big work |
| `epic-sync` | left out | - | writes to shared GitHub issues through ECC scripts; `ult board` tracks big work |
| `epic-unblock` | left out | - | writes to shared GitHub issues through ECC scripts; `ult board` tracks big work |
| `epic-validate` | left out | - | writes to shared GitHub issues through ECC scripts; `ult board` tracks big work |
| `evolve` | left out | - | belongs to ECC's instinct store; Ultimatum has `ult learn` |
| `fastapi-review` | merged | `skills/work/references/domains/python.md` | reached by asking in plain words; no extra command |
| `feature-dev` | covered | `skills/work/references/feature-planning.md` | already there |
| `flutter-build` | merged | `skills/work/references/domains/flutter-dart.md` | reached by asking in plain words; no extra command |
| `flutter-review` | merged | `skills/work/references/domains/flutter-dart.md` | reached by asking in plain words; no extra command |
| `flutter-test` | merged | `skills/work/references/domains/flutter-dart.md` | reached by asking in plain words; no extra command |
| `gan-build` | merged | `skills/work/references/domains/llm-apps.md` | reached by asking in plain words; no extra command |
| `gan-design` | merged | `skills/work/references/domains/llm-apps.md` | reached by asking in plain words; no extra command |
| `go-build` | merged | `skills/work/references/domains/go.md` | reached by asking in plain words; no extra command |
| `go-review` | merged | `skills/work/references/domains/go.md` | reached by asking in plain words; no extra command |
| `go-test` | merged | `skills/work/references/domains/go.md` | reached by asking in plain words; no extra command |
| `gradle-build` | merged | `skills/work/references/domains/kotlin-android.md` | reached by asking in plain words; no extra command |
| `harness-audit` | left out | - | ECC installer, catalogue or upkeep |
| `hookify` | user decides | - | user-written blocking or nagging rules |
| `hookify-configure` | user decides | - | user-written blocking or nagging rules |
| `hookify-help` | user decides | - | user-written blocking or nagging rules |
| `hookify-list` | user decides | - | user-written blocking or nagging rules |
| `instinct-export` | left out | - | belongs to ECC's instinct store; Ultimatum has `ult learn` |
| `instinct-import` | left out | - | belongs to ECC's instinct store; Ultimatum has `ult learn` |
| `instinct-status` | left out | - | belongs to ECC's instinct store; Ultimatum has `ult learn` |
| `issue-review` | merged | `skills/work/references/domains/legacy-code.md` | reached by asking in plain words; no extra command |
| `jira` | merged | `skills/work/references/domains/business-ops.md` | reached by asking in plain words; no extra command |
| `kotlin-build` | merged | `skills/work/references/domains/kotlin-android.md` | reached by asking in plain words; no extra command |
| `kotlin-review` | merged | `skills/work/references/domains/kotlin-android.md` | reached by asking in plain words; no extra command |
| `kotlin-test` | merged | `skills/work/references/domains/kotlin-android.md` | reached by asking in plain words; no extra command |
| `learn` | covered | `skills/learn/SKILL.md` | already there |
| `learn-eval` | covered | `skills/learn/SKILL.md` | already there |
| `loop-start` | merged | `skills/work/references/domains/llm-apps.md` | reached by asking in plain words; no extra command |
| `loop-status` | merged | `skills/work/references/domains/llm-apps.md` | reached by asking in plain words; no extra command |
| `marketing-campaign` | merged | `skills/work/references/domains/writing-brand.md` | reached by asking in plain words; no extra command |
| `model-route` | covered | `skills/work/references/orchestration.md` | already there |
| `multi-backend` | user decides | - | sends code to other model vendors; costs money |
| `multi-execute` | user decides | - | sends code to other model vendors; costs money |
| `multi-frontend` | user decides | - | sends code to other model vendors; costs money |
| `multi-plan` | user decides | - | sends code to other model vendors; costs money |
| `multi-workflow` | user decides | - | sends code to other model vendors; costs money |
| `orch-add-feature` | covered | `skills/work/references/feature-planning.md` | already there |
| `orch-build-mvp` | covered | `skills/work/references/feature-planning.md` | already there |
| `orch-change-feature` | covered | `skills/work/references/feature-planning.md` | already there |
| `orch-fix-defect` | covered | `skills/work/references/debugging.md` | already there |
| `orch-refine-code` | covered | `skills/work/references/craft/coding-discipline/smallest-change.md` | already there |
| `orch-review` | covered | `skills/review/SKILL.md` | already there |
| `plan` | covered | `skills/work/references/feature-planning.md` | already there |
| `plan-canvas` | left out | - | needs ECC's own local web app |
| `plan-prd` | merged | `skills/work/references/domains/planning.md` | reached by asking in plain words; no extra command |
| `pm2` | merged | `skills/work/references/domains/containers-cloud.md` | reached by asking in plain words; no extra command |
| `pr` | covered | `skills/work/references/ship.md` | already there |
| `project-init` | left out | - | ECC installer, catalogue or upkeep |
| `projects` | left out | - | ECC installer, catalogue or upkeep |
| `promote` | left out | - | belongs to ECC's instinct store; Ultimatum has `ult learn` |
| `prp-commit` | covered | `skills/work/references/craft/caveman/terse-artifacts.md` | already there |
| `prp-implement` | covered | `skills/work/references/craft/superpowers/plan-execution.md` | already there |
| `prp-plan` | covered | `skills/work/references/feature-planning.md` | already there |
| `prp-pr` | covered | `skills/work/references/ship.md` | already there |
| `prp-prd` | merged | `skills/work/references/domains/planning.md` | reached by asking in plain words; no extra command |
| `prune` | left out | - | belongs to ECC's instinct store; Ultimatum has `ult learn` |
| `python-review` | merged | `skills/work/references/domains/python.md` | reached by asking in plain words; no extra command |
| `quality-gate` | covered | `scripts/ultlib/run.py` | already there |
| `react-build` | covered | `skills/work/references/react.md` | already there |
| `react-review` | covered | `skills/work/references/react.md` | already there |
| `react-test` | covered | `skills/work/references/react.md` | already there |
| `refactor-clean` | merged | `skills/work/references/domains/legacy-code.md` | reached by asking in plain words; no extra command |
| `resume-session` | covered | `skills/work/references/handoff.md` | already there |
| `review-pr` | covered | `skills/review/SKILL.md` | already there |
| `rust-build` | merged | `skills/work/references/domains/rust.md` | reached by asking in plain words; no extra command |
| `rust-review` | merged | `skills/work/references/domains/rust.md` | reached by asking in plain words; no extra command |
| `rust-test` | merged | `skills/work/references/domains/rust.md` | reached by asking in plain words; no extra command |
| `santa-loop` | covered | `skills/work/references/craft/superpowers/review-rounds.md` | already there |
| `save-session` | covered | `skills/work/references/handoff.md` | already there |
| `security-scan` | user decides | - | downloads and runs an outside scanner |
| `sessions` | covered | `skills/work/references/handoff.md` | already there |
| `setup-pm` | left out | - | ECC installer, catalogue or upkeep |
| `skill-create` | covered | `skills/work/references/skill-author.md` | already there |
| `skill-health` | covered | `skills/work/references/skill-evaluation.md` | already there |
| `skill-host-compat` | left out | - | ECC installer, catalogue or upkeep |
| `test-coverage` | merged | `skills/work/references/domains/test-upkeep.md` | reached by asking in plain words; no extra command |
| `token-card` | user decides | - | loads an outside page to draw a share image |
| `ui-canvas` | left out | - | needs ECC's own local web app |
| `update-codemaps` | covered | `skills/work/references/code-map.md` | already there |
| `update-docs` | merged | `skills/work/references/domains/legacy-code.md` | reached by asking in plain words; no extra command |
| `vue-review` | merged | `skills/work/references/domains/vue-angular.md` | reached by asking in plain words; no extra command |

## Rules (122)

| Item | Result | Where | Note |
|---|---|---|---|
| `README.md` | left out | - | install notes for ECC's rule files |
| `angular/coding-style.md` | merged | `skills/work/references/domains/vue-angular.md` | loaded only when that language is in play |
| `angular/hooks.md` | user decides | - | suggests automatic format, type or warning hooks after each edit; the commands themselves are in the vue-angular guide |
| `angular/patterns.md` | merged | `skills/work/references/domains/vue-angular.md` | loaded only when that language is in play |
| `angular/security.md` | merged | `skills/work/references/domains/vue-angular.md` | loaded only when that language is in play |
| `angular/testing.md` | merged | `skills/work/references/domains/vue-angular.md` | loaded only when that language is in play |
| `arkts/coding-style.md` | merged | `skills/work/references/domains/harmonyos.md` | loaded only when that language is in play |
| `arkts/hooks.md` | user decides | - | suggests automatic format, type or warning hooks after each edit; the commands themselves are in the harmonyos guide |
| `arkts/patterns.md` | merged | `skills/work/references/domains/harmonyos.md` | loaded only when that language is in play |
| `arkts/security.md` | merged | `skills/work/references/domains/harmonyos.md` | loaded only when that language is in play |
| `arkts/testing.md` | merged | `skills/work/references/domains/harmonyos.md` | loaded only when that language is in play |
| `common/agents.md` | left out | - | forces helper agents on every task; Ultimatum works solo by default |
| `common/code-review.md` | covered | `skills/review/SKILL.md` | already there |
| `common/coding-style.md` | covered | `skills/work/references/craft/coding-discipline/surgical-diff.md` | already there |
| `common/development-workflow.md` | covered | `skills/work/references/discovery.md` | already there |
| `common/git-workflow.md` | covered | `skills/work/references/ship.md` | already there |
| `common/hooks.md` | user decides | - | automatic hooks |
| `common/patterns.md` | covered | `skills/work/references/craft/coding-discipline/surgical-diff.md` | already there |
| `common/performance.md` | covered | `skills/work/references/context-efficiency.md` | already there |
| `common/security.md` | covered | `skills/work/references/security/secure-implementation.md` | already there |
| `common/testing.md` | covered | `skills/work/references/tdd.md` | already there |
| `cpp/coding-style.md` | merged | `skills/work/references/domains/cpp.md` | loaded only when that language is in play |
| `cpp/hooks.md` | user decides | - | suggests automatic format, type or warning hooks after each edit; the commands themselves are in the cpp guide |
| `cpp/patterns.md` | merged | `skills/work/references/domains/cpp.md` | loaded only when that language is in play |
| `cpp/security.md` | merged | `skills/work/references/domains/cpp.md` | loaded only when that language is in play |
| `cpp/testing.md` | merged | `skills/work/references/domains/cpp.md` | loaded only when that language is in play |
| `csharp/coding-style.md` | merged | `skills/work/references/domains/dotnet.md` | loaded only when that language is in play |
| `csharp/hooks.md` | user decides | - | suggests automatic format, type or warning hooks after each edit; the commands themselves are in the dotnet guide |
| `csharp/patterns.md` | merged | `skills/work/references/domains/dotnet.md` | loaded only when that language is in play |
| `csharp/security.md` | merged | `skills/work/references/domains/dotnet.md` | loaded only when that language is in play |
| `csharp/testing.md` | merged | `skills/work/references/domains/dotnet.md` | loaded only when that language is in play |
| `dart/coding-style.md` | merged | `skills/work/references/domains/flutter-dart.md` | loaded only when that language is in play |
| `dart/hooks.md` | user decides | - | suggests automatic format, type or warning hooks after each edit; the commands themselves are in the flutter-dart guide |
| `dart/patterns.md` | merged | `skills/work/references/domains/flutter-dart.md` | loaded only when that language is in play |
| `dart/security.md` | merged | `skills/work/references/domains/flutter-dart.md` | loaded only when that language is in play |
| `dart/testing.md` | merged | `skills/work/references/domains/flutter-dart.md` | loaded only when that language is in play |
| `fsharp/coding-style.md` | merged | `skills/work/references/domains/dotnet.md` | loaded only when that language is in play |
| `fsharp/hooks.md` | user decides | - | suggests automatic format, type or warning hooks after each edit; the commands themselves are in the dotnet guide |
| `fsharp/patterns.md` | merged | `skills/work/references/domains/dotnet.md` | loaded only when that language is in play |
| `fsharp/security.md` | merged | `skills/work/references/domains/dotnet.md` | loaded only when that language is in play |
| `fsharp/testing.md` | merged | `skills/work/references/domains/dotnet.md` | loaded only when that language is in play |
| `golang/coding-style.md` | merged | `skills/work/references/domains/go.md` | loaded only when that language is in play |
| `golang/hooks.md` | user decides | - | suggests automatic format, type or warning hooks after each edit; the commands themselves are in the go guide |
| `golang/patterns.md` | merged | `skills/work/references/domains/go.md` | loaded only when that language is in play |
| `golang/security.md` | merged | `skills/work/references/domains/go.md` | loaded only when that language is in play |
| `golang/testing.md` | merged | `skills/work/references/domains/go.md` | loaded only when that language is in play |
| `java/coding-style.md` | merged | `skills/work/references/domains/jvm.md` | loaded only when that language is in play |
| `java/hooks.md` | user decides | - | suggests automatic format, type or warning hooks after each edit; the commands themselves are in the jvm guide |
| `java/patterns.md` | merged | `skills/work/references/domains/jvm.md` | loaded only when that language is in play |
| `java/security.md` | merged | `skills/work/references/domains/jvm.md` | loaded only when that language is in play |
| `java/testing.md` | merged | `skills/work/references/domains/jvm.md` | loaded only when that language is in play |
| `kotlin/coding-style.md` | merged | `skills/work/references/domains/kotlin-android.md` | loaded only when that language is in play |
| `kotlin/hooks.md` | user decides | - | suggests automatic format, type or warning hooks after each edit; the commands themselves are in the kotlin-android guide |
| `kotlin/patterns.md` | merged | `skills/work/references/domains/kotlin-android.md` | loaded only when that language is in play |
| `kotlin/security.md` | merged | `skills/work/references/domains/kotlin-android.md` | loaded only when that language is in play |
| `kotlin/testing.md` | merged | `skills/work/references/domains/kotlin-android.md` | loaded only when that language is in play |
| `nuxt/coding-style.md` | merged | `skills/work/references/domains/vue-angular.md` | loaded only when that language is in play |
| `nuxt/hooks.md` | user decides | - | suggests automatic format, type or warning hooks after each edit; the commands themselves are in the vue-angular guide |
| `nuxt/patterns.md` | merged | `skills/work/references/domains/vue-angular.md` | loaded only when that language is in play |
| `nuxt/security.md` | merged | `skills/work/references/domains/vue-angular.md` | loaded only when that language is in play |
| `nuxt/testing.md` | merged | `skills/work/references/domains/vue-angular.md` | loaded only when that language is in play |
| `perl/coding-style.md` | merged | `skills/work/references/domains/perl.md` | loaded only when that language is in play |
| `perl/hooks.md` | user decides | - | suggests automatic format, type or warning hooks after each edit; the commands themselves are in the perl guide |
| `perl/patterns.md` | merged | `skills/work/references/domains/perl.md` | loaded only when that language is in play |
| `perl/security.md` | merged | `skills/work/references/domains/perl.md` | loaded only when that language is in play |
| `perl/testing.md` | merged | `skills/work/references/domains/perl.md` | loaded only when that language is in play |
| `php/coding-style.md` | merged | `skills/work/references/domains/php-laravel.md` | loaded only when that language is in play |
| `php/hooks.md` | user decides | - | suggests automatic format, type or warning hooks after each edit; the commands themselves are in the php-laravel guide |
| `php/patterns.md` | merged | `skills/work/references/domains/php-laravel.md` | loaded only when that language is in play |
| `php/security.md` | merged | `skills/work/references/domains/php-laravel.md` | loaded only when that language is in play |
| `php/testing.md` | merged | `skills/work/references/domains/php-laravel.md` | loaded only when that language is in play |
| `python/coding-style.md` | merged | `skills/work/references/domains/python.md` | loaded only when that language is in play |
| `python/fastapi.md` | merged | `skills/work/references/domains/python.md` | loaded only when that language is in play |
| `python/hooks.md` | user decides | - | suggests automatic format, type or warning hooks after each edit; the commands themselves are in the python guide |
| `python/patterns.md` | merged | `skills/work/references/domains/python.md` | loaded only when that language is in play |
| `python/security.md` | merged | `skills/work/references/domains/python.md` | loaded only when that language is in play |
| `python/testing.md` | merged | `skills/work/references/domains/python.md` | loaded only when that language is in play |
| `react-native/accessibility.md` | merged | `skills/work/references/domains/react-native.md` | loaded only when that language is in play |
| `react-native/coding-style.md` | merged | `skills/work/references/domains/react-native.md` | loaded only when that language is in play |
| `react-native/hooks.md` | user decides | - | suggests automatic format, type or warning hooks after each edit; the commands themselves are in the react-native guide |
| `react-native/patterns.md` | merged | `skills/work/references/domains/react-native.md` | loaded only when that language is in play |
| `react-native/performance.md` | merged | `skills/work/references/domains/react-native.md` | loaded only when that language is in play |
| `react-native/production-readiness.md` | merged | `skills/work/references/domains/react-native.md` | loaded only when that language is in play |
| `react-native/security.md` | merged | `skills/work/references/domains/react-native.md` | loaded only when that language is in play |
| `react-native/testing.md` | merged | `skills/work/references/domains/react-native.md` | loaded only when that language is in play |
| `react/coding-style.md` | covered | `skills/work/references/react.md` | already there |
| `react/hooks.md` | user decides | - | suggests automatic format, type or warning hooks after each edit |
| `react/patterns.md` | covered | `skills/work/references/react.md` | already there |
| `react/security.md` | covered | `skills/work/references/security/coverage-model.md` | already there |
| `react/testing.md` | covered | `skills/work/references/react.md` | already there |
| `ruby/coding-style.md` | merged | `skills/work/references/domains/ruby-rails.md` | loaded only when that language is in play |
| `ruby/hooks.md` | user decides | - | suggests automatic format, type or warning hooks after each edit; the commands themselves are in the ruby-rails guide |
| `ruby/patterns.md` | merged | `skills/work/references/domains/ruby-rails.md` | loaded only when that language is in play |
| `ruby/security.md` | merged | `skills/work/references/domains/ruby-rails.md` | loaded only when that language is in play |
| `ruby/testing.md` | merged | `skills/work/references/domains/ruby-rails.md` | loaded only when that language is in play |
| `rust/coding-style.md` | merged | `skills/work/references/domains/rust.md` | loaded only when that language is in play |
| `rust/hooks.md` | user decides | - | suggests automatic format, type or warning hooks after each edit; the commands themselves are in the rust guide |
| `rust/patterns.md` | merged | `skills/work/references/domains/rust.md` | loaded only when that language is in play |
| `rust/security.md` | merged | `skills/work/references/domains/rust.md` | loaded only when that language is in play |
| `rust/testing.md` | merged | `skills/work/references/domains/rust.md` | loaded only when that language is in play |
| `swift/coding-style.md` | merged | `skills/work/references/domains/swift-apple.md` | loaded only when that language is in play |
| `swift/hooks.md` | user decides | - | suggests automatic format, type or warning hooks after each edit; the commands themselves are in the swift-apple guide |
| `swift/patterns.md` | merged | `skills/work/references/domains/swift-apple.md` | loaded only when that language is in play |
| `swift/security.md` | merged | `skills/work/references/domains/swift-apple.md` | loaded only when that language is in play |
| `swift/testing.md` | merged | `skills/work/references/domains/swift-apple.md` | loaded only when that language is in play |
| `typescript/coding-style.md` | merged | `skills/work/references/domains/typescript-node.md` | loaded only when that language is in play |
| `typescript/hooks.md` | user decides | - | suggests automatic format, type or warning hooks after each edit; the commands themselves are in the typescript-node guide |
| `typescript/patterns.md` | merged | `skills/work/references/domains/typescript-node.md` | loaded only when that language is in play |
| `typescript/security.md` | merged | `skills/work/references/domains/typescript-node.md` | loaded only when that language is in play |
| `typescript/testing.md` | merged | `skills/work/references/domains/typescript-node.md` | loaded only when that language is in play |
| `vue/coding-style.md` | merged | `skills/work/references/domains/vue-angular.md` | loaded only when that language is in play |
| `vue/hooks.md` | user decides | - | suggests automatic format, type or warning hooks after each edit; the commands themselves are in the vue-angular guide |
| `vue/patterns.md` | merged | `skills/work/references/domains/vue-angular.md` | loaded only when that language is in play |
| `vue/security.md` | merged | `skills/work/references/domains/vue-angular.md` | loaded only when that language is in play |
| `vue/testing.md` | merged | `skills/work/references/domains/vue-angular.md` | loaded only when that language is in play |
| `web/coding-style.md` | covered | `skills/work/references/ui.md` | already there |
| `web/design-quality.md` | covered | `skills/work/references/ui.md` | already there |
| `web/hooks.md` | user decides | - | suggests automatic format, type or warning hooks after each edit |
| `web/patterns.md` | covered | `skills/work/references/ui.md` | already there |
| `web/performance.md` | covered | `skills/website/references/craft/taste/performance.md` | already there |
| `web/security.md` | covered | `skills/work/references/security/coverage-model.md` | already there |
| `web/testing.md` | covered | `skills/work/references/browser-verification.md` | already there |

## Hook files (10)

| Item | Result | Where | Note |
|---|---|---|---|
| `README.md` | user decides | - | the hook set itself; each hook has its own row below |
| `antigravity-hooks.json` | left out | - | adapter for another agent product |
| `codex-hooks.json` | left out | - | adapter for another agent product |
| `hermes/check-console-log.py` | left out | - | adapter for another agent product |
| `hermes/config-protection.py` | left out | - | adapter for another agent product |
| `hooks.json` | user decides | - | the hook set itself; each hook has its own row below |
| `hooks.metadata.json` | user decides | - | the hook set itself; each hook has its own row below |
| `memory-persistence/README.md` | left out | - | description of the session save and load hooks; `ult handoff` does this |
| `memory-persistence/hooks.json` | left out | - | description of the session save and load hooks; `ult handoff` does this |
| `qoder-hooks.json` | left out | - | adapter for another agent product |

## Hooks (31)

| Item | Result | Where | Note |
|---|---|---|---|
| `post:dispatcher:async` | user decides | - | mixed warnings after each tool call |
| `post:dispatcher:sync` | user decides | - | mixed warnings after each tool call |
| `post:failure:capsule-recorder` | left out | - | opt-in recording for ECC's evals |
| `post:mcp-health-check` | left out | - | records activity for ECC's own stores; `ult learn observe` keeps local counts only |
| `post:skill:track` | left out | - | records activity for ECC's own stores; `ult learn observe` keeps local counts only |
| `pre:bash:dispatcher` | user decides | - | can block: checks before commit, plus tmux and push reminders |
| `pre:compact` | left out | - | session save and load; Ultimatum's handoff hook does this |
| `pre:config-protection` | user decides | - | blocks edits to linter settings |
| `pre:edit-write:gateguard-fact-force` | user decides | - | blocks until questions are answered |
| `pre:edit-write:suggest-compact` | user decides | - | nags |
| `pre:governance-capture` | left out | - | records activity for ECC's own stores; `ult learn observe` keeps local counts only |
| `pre:hookify-runtime` | user decides | - | runs user-written blocking or nagging rules |
| `pre:mcp-health-check` | user decides | - | blocks calls to servers it marks unhealthy |
| `pre:observe:continuous-learning` | left out | - | records activity for ECC's own stores; `ult learn observe` keeps local counts only |
| `pre:powershell:gateguard-fact-force` | user decides | - | blocks until questions are answered |
| `pre:write:doc-file-warning` | user decides | - | nags |
| `prompt:hookify-runtime` | user decides | - | runs user-written blocking or nagging rules |
| `session-start:plan-canvas-sessions` | left out | - | belongs to plan canvas |
| `session:end:capsule-recorder` | left out | - | opt-in recording for ECC's evals |
| `session:end:marker` | left out | - | session save and load; Ultimatum's handoff hook does this |
| `session:start` | left out | - | session save and load; Ultimatum's handoff hook does this |
| `session:start:capsule-recorder` | left out | - | opt-in recording for ECC's evals |
| `stop:check-console-log` | user decides | - | nags |
| `stop:cost-tracker` | left out | - | `ult usage` reads costs on request |
| `stop:desktop-notify` | user decides | - | desktop pop-up after each answer |
| `stop:evaluate-session` | left out | - | records activity for ECC's own stores; `ult learn observe` keeps local counts only |
| `stop:format-typecheck` | user decides | - | reformats edited files and type-checks at every stop |
| `stop:hookify-runtime` | user decides | - | runs user-written blocking or nagging rules |
| `stop:plan-canvas-pending` | left out | - | belongs to plan canvas |
| `stop:session-end` | left out | - | session save and load; Ultimatum's handoff hook does this |
| `user-prompt:context-gate` | user decides | - | opt-in block when the chat is nearly full |
