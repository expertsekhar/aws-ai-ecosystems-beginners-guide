# Lab 2.1 — Region, identity and service boundaries

**Goal:** understand that AWS identity and Region are separate dimensions of an architecture.

## Steps
1. Select a named profile and Region using environment variables or the AWS CLI.
2. Run `python chapter-02/examples/region_and_identity_check.py`.
3. Compare the configured Region with the Region shown in the AWS console.
4. Before choosing an AI service, check its current Region availability, model access, quotas and data-residency requirements.

## Discussion
- IAM identity is not tied to a single Region.
- Some control-plane operations are global; many service resources are regional.
- A service being available in a Region does not guarantee that every model or feature is available there.

## Cost and cleanup
This is a read-only STS check. No resources are created. Check the official service documentation before deploying any later exercise.
