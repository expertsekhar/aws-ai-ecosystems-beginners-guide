# Lab 4.1 — Select an AWS AI service for a use case

**Goal:** map a business requirement to a candidate AWS AI service, then validate the choice.

## Run the helper
```bash
python chapter-04/examples/ai_service_selector.py
```

Try: customer-support assistant, invoice extraction, call transcription, product image analysis, and demand forecasting.

## Decision checklist
Before choosing, document:
- input and output data types
- accuracy and latency targets
- throughput and scaling expectations
- data sensitivity, residency and retention
- human review and failure handling
- model customisation requirements
- expected request volume and total cost

The script is an educational rule-of-thumb only. It is not an authoritative AWS service catalogue. Validate current capabilities, pricing and Region support in AWS documentation.
