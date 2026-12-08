"""Optional GenAI explanation. Works without an API key using a safe fallback."""
import os
from dotenv import load_dotenv

load_dotenv()

def explain_transaction(row):
    """Explain a flagged expense. AI output is advisory and needs human review."""
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        reasons = []
        if bool(row.get("Potential_Duplicate", False)):
            reasons.append("possible duplicate claim pattern")
        if bool(row.get("Missing_Receipt_Flag", False)):
            reasons.append("receipt is missing")
        if bool(row.get("Over_Policy_Flag", False)):
            reasons.append("amount exceeds the configured policy limit")
        if bool(row.get("Missing_Approval_Flag", False)):
            reasons.append("approval is still pending")
        reason_text = "; ".join(reasons) if reasons else "an unusual pattern was identified"
        return (
            f"Review suggested because {reason_text}. "
            "Verify the original receipt, policy applicability and approval trail. "
            "This is a screening signal, not a finding of misconduct."
        )

    try:
        from openai import OpenAI
        client = OpenAI(api_key=api_key)
        model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
        prompt = (
            "You are assisting a finance reviewer. Explain the following synthetic "
            "expense screening flags in plain language. Do not accuse anyone of fraud. "
            "Give verification steps and state that a human must decide. "
            f"Expense data: {row.to_dict()}"
        )
        response = client.chat.completions.create(
            model=model,
            messages=[
                {"role": "system", "content": "Be concise, cautious and evidence-based."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.2,
        )
        return response.choices[0].message.content
    except Exception as exc:
        return f"GenAI service unavailable ({type(exc).__name__}). Use manual review of the flags."
