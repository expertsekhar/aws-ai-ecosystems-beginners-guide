# AWS AI Ecosystems: A Beginner’s Guide

**Author:** Satya Sekhar Das Mandal

Companion repository for the book. It contains runnable examples, architecture references, guided labs, checkpoints, and links to official AWS documentation.

> AWS services, model availability, Regions, quotas, and SDK interfaces change. Verify current details in the linked AWS documentation before running a lab.

## Learning path

1. Start with `getting-started/` and the AWS account safety checklist.
2. Follow the chapter folders in numerical order.
3. Read each lab's prerequisites and estimated cost exposure before deploying anything.
4. Complete the checkpoint and record your observations.
5. Delete resources using the cleanup steps immediately after each lab.

## Repository map

- `getting-started/` — environment setup, identity, budget alerts and safe defaults
- `chapter-01` … `chapter-30` — chapter-aligned examples, labs, diagrams and checkpoints
- `architecture/` — reusable ecosystem and enterprise reference diagrams
- `shared/` — common Python helpers and configuration templates
- `docs/` — AWS references and troubleshooting

## Safety and cost controls

- Never commit AWS access keys, secret keys, session tokens, `.env` files, or personal data.
- Prefer IAM roles and temporary credentials; use least-privilege permissions.
- Set an AWS Budget and billing alert before running labs.
- Labs are **not guaranteed to be free**. Managed AI endpoints, model invocation, storage, networking, logging and training can incur charges.
- Every deployable lab must document cost drivers, teardown steps, and verification that resources were removed.
- Do not deploy public endpoints or expose data unless the lab explicitly requires it and the security implications are understood.

## Quick start

```bash
git clone https://github.com/expertsekhar/aws-ai-ecosystems-beginners-guide.git
cd aws-ai-ecosystems-beginners-guide
python -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
```

## License

Code samples are provided for educational use. Confirm the final repository license before public release. AWS service names and logos are trademarks of Amazon.com, Inc. or its affiliates; this project is independent and is not endorsed by AWS.
