# AI Governance and Risk Assessment

| Risk | Potential impact | Proposed control |
|---|---|---|
| Sensitive data exposure | Employee information may be disclosed | Use synthetic data; mask personal data; restrict access |
| False positives | Legitimate claims may be escalated | Human review and documented override |
| False negatives | Unusual claims may not be flagged | Combine rules, model monitoring and periodic testing |
| Model drift | Patterns may change over time | Monitor performance and retrain only with approval |
| Bias | Some groups or departments may be disproportionately flagged | Compare flag rates and investigate disparities |
| Poor input quality | Incorrect results | Validate required fields, formats and ranges |
| GenAI hallucination | Incorrect explanations | Ground explanations in recorded flags; verify outputs |
| Unauthorised access | Data misuse | Least-privilege access and secure credential storage |

## Human oversight
Risk scores and model flags are screening aids only. They are not proof of fraud, misconduct or policy breach. A designated reviewer must verify source documents, policy applicability and context before making a decision.

## Model limitations
The Isolation Forest model in this project is trained on the available synthetic data and uses only amount and policy limit. It is a learning demonstration, not a validated production model. It does not establish fraud labels or estimate the probability of fraud.

## Data governance
- Use synthetic or appropriately authorised data.
- Minimise the fields shared with external AI services.
- Never commit API keys or credentials.
- Define retention, access and deletion rules before production use.
- Keep an audit trail of reviews and overrides.
