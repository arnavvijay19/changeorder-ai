from __future__ import annotations

from dataclasses import dataclass
import re


@dataclass(frozen=True)
class ChangeOrderDraft:
    status: str
    client_name: str
    project_name: str
    trade: str
    original_scope_summary: str
    proposed_work: str
    assumptions: list[str]
    missing_information: list[str]
    risks: list[str]
    next_steps: list[str]

    def render_markdown(self) -> str:
        def section(title: str, items: list[str]) -> str:
            return f"## {title}\n" + "\n".join(f"- {item}" for item in items)

        header = "\n".join(
            [
                "# Change Order Draft",
                f"**Status:** {self.status}",
                f"**Client:** {self.client_name or 'To be confirmed'}",
                f"**Project:** {self.project_name or 'To be confirmed'}",
                f"**Trade:** {self.trade or 'To be confirmed'}",
                "",
                "## Original scope summary",
                self.original_scope_summary,
                "",
                "## Proposed additional work",
                self.proposed_work,
            ]
        )
        return "\n\n".join(
            [
                header,
                section("Assumptions", self.assumptions),
                section("Information required before pricing", self.missing_information),
                section("Risks / scope conflicts", self.risks),
                section("Next steps", self.next_steps),
                "## Approval block\nCustomer approval: To be confirmed\n\nAuthorized price: To be confirmed\n\nSchedule impact: To be confirmed",
            ]
        )


def generate_change_order(
    original_scope: str,
    client_request: str,
    client_name: str = "",
    project_name: str = "",
    trade: str = "",
) -> ChangeOrderDraft:
    scope = _clean(original_scope)
    request = _clean(client_request)
    request_items = _request_items(request)
    exclusions = _exclusions(scope)

    risks = []
    combined = f"{scope} {request}".lower()
    for excluded in exclusions:
        if _overlaps(excluded, request):
            risks.append(f"Potential conflict with original exclusion: {excluded}.")
    if "outlet" in combined and "sink" in combined:
        risks.append("Verify outlet location, code requirements, and any water-clearance restrictions before work.")
    if "cabinet" in combined and not any("cabinet" in item.lower() for item in risks):
        risks.append("Confirm whether cabinet modification is required; it may be outside the original scope.")
    if not risks:
        risks.append("Confirm site conditions and access before authorizing additional work.")

    proposed = "; ".join(request_items) if request_items else request or "Client request to be clarified."
    return ChangeOrderDraft(
        status="DRAFT — NOT APPROVED",
        client_name=client_name,
        project_name=project_name,
        trade=trade,
        original_scope_summary=scope or "Original scope was not provided.",
        proposed_work=proposed,
        assumptions=[
            "This draft describes requested work only; it is not a binding quote or authorization to proceed.",
            "Existing site conditions, access, materials, and permitting requirements must be verified by the contractor.",
        ],
        missing_information=[
            "Price: labor, materials, markup, tax, and any permit fees are to be confirmed by the contractor.",
            "Schedule impact: start date, duration, and dependencies are to be confirmed.",
            "Exact locations, quantities, product specifications, and finish selections are to be confirmed with the client.",
        ],
        risks=risks,
        next_steps=[
            "Estimator verifies scope on site and records quantities/specifications.",
            "Contractor enters authorized price and schedule impact.",
            "Send the completed change order to the customer for written approval before work begins.",
        ],
    )


def _clean(text: str) -> str:
    return re.sub(r"\s+", " ", text or "").strip()


def _request_items(request: str) -> list[str]:
    if not request:
        return []
    normalized = re.sub(r"\b(and|also)\b", ";", request, flags=re.I)
    pieces = [piece.strip(" .,:;?!") for piece in re.split(r"[;\n]", normalized) if piece.strip(" .,:;?!")]
    return pieces or [request]


def _exclusions(scope: str) -> list[str]:
    match = re.search(r"excluded\s*:\s*(.*)", scope, flags=re.I)
    if not match:
        return []
    text = match.group(1).strip()
    pairs = re.findall(r"(?:moving\s+)?(?:plumbing|electrical|hvac)|(?:cabinet|drywall|permit)\s+(?:alteration|fees?)", text, flags=re.I)
    if pairs:
        return [pair.strip(" .-") for pair in pairs]
    parts = re.split(r"[;,]|\s+and\s+", text, flags=re.I)
    return [part.strip(" .-") for part in parts if part.strip(" .-")]


def _overlaps(exclusion: str, request: str) -> bool:
    words = {word for word in re.findall(r"[a-z]{4,}", exclusion.lower()) if word not in {"moving", "alteration", "existing"}}
    request_words = set(re.findall(r"[a-z]{4,}", request.lower()))
    if words == {"plumbing"} and any(word in request_words for word in {"sink", "drain", "water", "faucet"}):
        return True
    return bool(words & request_words)
