# Repository Quality and Reader-Readiness Audit

**Project:** AWS AI Ecosystems: A Beginner's Guide  
**Author:** Satya Sekhar Das Mandal  
**Scope:** Repository structure, chapter resources, learning labs, companion mapping, Python quality automation, and GitHub Pages publishing configuration.

## Executive result

The repository has a complete 20-chapter companion structure. Each chapter has a guide, a Python example, a hands-on lab, and a Mermaid diagram. The book-to-code map now reflects the chapter guide titles and provides direct links to the corresponding resources.

The automated Python quality workflow has passed on the latest completed run checked during this audit. GitHub Pages deployment is **not yet successful**: the deployment workflow fails at the Configure Pages step, so the portal must not yet be represented as a live published website.

## Checks completed

| Area | Result | Notes |
|---|---|---|
| Chapter structure | Pass | Chapters 01–20 each contain README, example, lab, and diagram files. |
| Book-to-code map | Pass | 20 chapter rows; direct links to guide, example, lab, and diagram. |
| Map link integrity | Pass | All 80 chapter-resource links were checked against the repository tree. |
| Portal structure | Pass | Portal contains 20 chapter cards, searchable chapter names/topics, and a link to the cross-reference. |
| Chapter guides and labs | Reviewed | All 20 guides and all 20 labs were inspected for purpose, run steps, and safety/prerequisite notes. |
| Python source inventory | Pass | One or more example files are present for every chapter; CI compiles all Python files. |
| Python automated checks | Pass | Latest completed Python quality workflow checked during this audit succeeded. |
| Live AWS integration tests | Not run | These require the reader's AWS account, credentials, model/service access, permissions, and may incur charges. |
| GitHub Pages deployment | Action required | Configure Pages failed before artifact upload/deployment. No published portal URL has been verified. |

## Important implementation boundaries

The repository intentionally contains both cloud-connected examples and local teaching simulations. They should not be described as equivalent:

- Chapters 01–02 use AWS STS read-only identity checks and require configured AWS credentials.
- Chapters 05–06 invoke foundation models through Amazon Bedrock and can incur inference charges.
- Chapters 08–09 require an existing Knowledge Base or deployed Bedrock Agent respectively.
- Chapters 03–04, 07, and 10–20 primarily use local examples, validators, deterministic checks, or simulations.
- Chapter 11 prepares a multimodal request payload locally; it does not upload an image or invoke a model.
- Chapter 12 uses TF-IDF as a local retrieval teaching aid; it is not a neural embedding model.
- Chapter 13 uses illustrative deterministic checks; it is not a comprehensive model benchmark.
- Chapter 14 validates JSONL data locally; it does not submit a model customization job.
- Chapter 17 uses in-memory event routing; it is not a durable event-processing service.
- Chapter 18 demonstrates a local release gate; it does not deploy a model.
- Chapter 19 uses synthetic usage data and illustrative rates; its estimates are not AWS billing statements.
- Chapter 20 is a deterministic reference workflow simulation, not production-secure retrieval or a deployed enterprise assistant.

## Reader setup and safety

Before running the examples, readers should:

1. Use a dedicated learning AWS account or sandbox and a least-privilege identity.
2. Configure credentials through the AWS CLI, IAM Identity Center, or another supported credential provider; never place access keys in source code.
3. Check model access, Region support, service quotas, API requirements, and current AWS pricing.
4. Use synthetic or approved test data. Do not submit personal, confidential, regulated, or customer information to model endpoints without authorization.
5. Review each lab's prerequisites and cost notes before running it.
6. Clean up any cloud resources created manually during an exercise and review billing after billable inference or service use.

## GitHub Pages action required

Open the repository's **Settings → Pages** and select **GitHub Actions** as the build and deployment source. Then rerun or inspect the **Deploy learning portal to GitHub Pages** workflow in the Actions tab. Confirm that the deployment job succeeds and that GitHub displays the published URL before sharing the portal as live.

The portal source is in [docs/portal](portal/), and the workflow is [pages.yml](../.github/workflows/pages.yml).

## Final assessment

The repository is suitable for continued editorial and technical development as a companion learning resource. The automated Python checks provide syntax and selected local smoke coverage, not a guarantee that every example works against every AWS account, Region, model, or service configuration. Live AWS validation and successful GitHub Pages publication remain explicit release checks.
