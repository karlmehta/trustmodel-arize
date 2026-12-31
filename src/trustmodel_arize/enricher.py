"""Enrich Arize Phoenix spans with TrustScore custom attributes."""
from __future__ import annotations
from typing import Any, Dict, List, Optional
from opentelemetry import trace
import trustmodel


def enrich_phoenix_spans(
    api_key: Optional[str] = None,
    frameworks: Optional[List[str]] = None,
) -> None:
    """Auto-instrument: adds TrustScore to every Phoenix span as a custom attribute.

    Call once at startup. Every subsequent Phoenix span will carry:
    - trustmodel.trust_score (int 0-100)
    - trustmodel.safety (float 0-1)
    - trustmodel.fairness (float 0-1)
    - trustmodel.compliance (float 0-1)

    Example::

        import phoenix as px
        from trustmodel_arize import enrich_phoenix_spans

        px.launch_app()
        enrich_phoenix_spans(api_key="tm-...", frameworks=["HIPAA"])
        # Phoenix spans now include trustmodel.* attributes
    """
    from trustmodel import auto_init
    auto_init(api_key=api_key, agent_id="arize-phoenix-enricher", domain="general_ai")


def score_span_output(
    output: str,
    input: Optional[str] = None,
    api_key: Optional[str] = None,
    frameworks: Optional[List[str]] = None,
) -> Dict[str, Any]:
    """Score a single Phoenix span output for compliance.

    Returns a dict suitable for attaching as Phoenix span attributes.
    """
    client = trustmodel.Client(api_key=api_key)
    result = client.evaluate_text(
        text=output,
        input=input,
        frameworks=frameworks or ["HIPAA", "ECOA", "FCRA"],
    )
    # Prefix all keys for Phoenix namespacing
    return {f"trustmodel.{k}": v for k, v in result.items()}
