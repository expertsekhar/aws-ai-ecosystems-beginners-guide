# AWS AI Ecosystems: A Beginner's Guide

Companion repository for the book by **Satya Sekhar Das Mandal**. It contains beginner-friendly examples, architecture diagrams, checkpoints, and hands-on labs.

## Learning path

| Chapter | Focus | Practical material |
|---|---|---|
| 01 | AWS foundations | Environment and identity check |
| 02 | Accounts, Regions, and identity | Region and identity check |
| 03 | Machine learning foundations | Local classification |
| 04 | AWS AI service selection | Service selection helper |
| 05 | First foundation-model call | Bedrock Converse |
| 06 | Amazon Nova | Nova Converse |
| 07 | Prompt engineering | Prompt evaluation |
| 08 | Retrieval-Augmented Generation | Knowledge Base query |
| 09 | Managed agents | Invoke a deployed Bedrock Agent |
| 10 | Agent orchestration | Bounded local workflow |
| 11 | Multimodal AI | Image request preparation |
| 12 | Embeddings and vector search | Local semantic retrieval |
| 13 | Model evaluation | Deterministic evaluation harness |
| 14 | Model customization | JSONL training-data validator |
| 15 | Responsible AI governance | AI risk register |
| 16 | AWS AI security architecture | Security posture checklist |
| 17 | Enterprise AI integration | Event routing and idempotency |
| 18 | MLOps and LLMOps | Deterministic release gate |
| 19 | AI observability and cost optimization | Synthetic token-cost estimator |
| 20 | Enterprise AI reference implementation | Governed workflow simulation |


## Companion learning portal

A searchable, mobile-friendly chapter portal is maintained in [docs/portal](docs/portal/). It links each of the 20 chapters to its guide, labs, and example directories. The portal is configured for GitHub Pages deployment through [the Pages workflow](.github/workflows/pages.yml).

To publish it, open **Settings → Pages** in the repository and ensure the build and deployment source is **GitHub Actions**. Then open the **Actions** tab and check the “Deploy learning portal to GitHub Pages” workflow. Once deployment succeeds, GitHub will show the published site URL in the Pages settings and workflow deployment environment.

## Book-to-code cross-reference

Use the [book-to-code map](docs/book-map.md) to move from each chapter topic to its repository guide, Python example, hands-on lab, architecture diagram, and execution notes. The map follows the current repository chapter structure and does not assign print page numbers.

## Quick start

```bash
git clone https://github.com/expertsekhar/aws-ai-ecosystems-beginners-guide.git
cd aws-ai-ecosystems-beginners-guide
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

On Windows PowerShell, activate with `.venv\\Scripts\\Activate.ps1`. The requirements file includes `scikit-learn` for the local classification and TF-IDF retrieval examples. Other chapter-specific AWS prerequisites are documented in each lab. AWS examples use the standard credential provider chain; never hard-code access keys.

## Quality checks\n\nA GitHub Actions workflow compiles all Python examples and runs selected local, non-AWS smoke examples on pushes, pull requests, and manual dispatch. AWS-connected examples are intentionally excluded from automated execution because they require credentials, permissions, and may incur charges. A passing workflow does not mean live AWS integrations have been tested.\n\n## AWS cost and safety

- Check model availability, permissions, and pricing in your selected Region.
- AWS inference, retrieval, and customization can incur charges.
- Examples do not provision infrastructure unless a lab explicitly says so.
- Use test data and least-privilege IAM policies.
- Never commit credentials, customer data, or confidential documents.
- Treat model output and retrieved content as untrusted input.

## Quality and reader-readiness audit

See the [repository quality and reader-readiness audit](docs/quality-audit.md) for checked resources, test coverage, implementation boundaries, and the remaining GitHub Pages publishing action.

## Documentation

See [AWS references](docs/aws-references.md), [architecture](architecture/README.md), and [security guidance](SECURITY.md).

## Disclaimer

AWS service capabilities, API support, model IDs, pricing, and regional availability change. Verify current AWS documentation before deployment. Examples are educational and require review before production use.
