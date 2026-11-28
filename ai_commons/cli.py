
"""
AI Commons — Command Line Interface
Version: 0.2

Runs a complete manual collaboration session
between two independent AI providers.
"""

import json
from pathlib import Path

from ai_commons.coordinator import CollaborationCoordinator
from ai_commons.synthesis import CollaborationSynthesis
from ai_commons.integrity import (
    add_integrity_hash,
    verify_integrity,
)


def read_multiline(prompt):
    if prompt:
        print(prompt)

    print(
        "Paste your text below. "
        "Type END on a new line when finished."
    )

    lines = []

    while True:
        line = input()

        if line.strip() == "END":
            break

        lines.append(line)

    result = "\n".join(lines).strip()

    if not result:
        raise ValueError("Input cannot be empty")

    return result


def collect_items(prompt):
    items = []

    print(prompt)
    print(
        "Enter one item per line. "
        "Press Enter on an empty line to finish."
    )

    while True:
        value = input("> ").strip()

        if not value:
            break

        items.append(value)

    return items


def run_session():

    print("\n================================")
    print("       AI COMMONS")
    print(" Intelligence Without Borders")
    print("================================\n")

    # STAGE 1: Start session

    question = read_multiline(
        "Enter the research question:"
    )

    coordinator = CollaborationCoordinator(question)

    print("\n--- STAGE 1: INDEPENDENT RESPONSES ---")

    independent_prompt = (
        coordinator.get_independent_prompt()
    )

    print(
        "\nSend this same prompt independently "
        "to both providers:\n"
    )

    print(independent_prompt)

    for provider in coordinator.providers:

        print(
            f"\nPaste the independent response from {provider}:"
        )

        response = read_multiline("")

        coordinator.record_independent_response(
            provider,
            response
        )

    print("\nBoth independent responses recorded.")

    # STAGE 2: Cross-review

    print("\n--- STAGE 2: CROSS-REVIEW ---")

    for reviewer in coordinator.providers:

        review_prompt = (
            coordinator.get_cross_review_prompt(
                reviewer
            )
        )

        print(
            f"\nCross-review prompt for {reviewer}:\n"
        )

        print(review_prompt)

        review = read_multiline(
            f"\nPaste the cross-review completed by {reviewer}:"
        )

        coordinator.record_cross_review(
            reviewer,
            review
        )

    print("\nBoth cross-reviews recorded.")

    # STAGE 3: Human-entered synthesis

    print("\n--- STAGE 3: HUMAN-ENTERED SYNTHESIS ---")

    synthesis = CollaborationSynthesis(
        coordinator.session
    )

    agreements = collect_items(
        "\nEnter points of agreement:"
    )

    for item in agreements:
        synthesis.add_agreement(
            item,
            "requires_independent_verification"
        )

    disagreements = collect_items(
        "\nEnter points of disagreement:"
    )

    for item in disagreements:
        synthesis.add_disagreement(
            item,
            {
                "Grok": (
                    "See original contributions and reviews."
                ),
                "Gemini": (
                    "See original contributions and reviews."
                ),
            }
        )

    evidence_gaps = collect_items(
        "\nEnter evidence gaps:"
    )

    for item in evidence_gaps:
        synthesis.add_evidence_gap(item)

    questions = collect_items(
        "\nEnter unresolved questions:"
    )

    for item in questions:
        synthesis.add_unresolved_question(item)

    recommendations = collect_items(
        "\nEnter proposed recommendations:"
    )

    for item in recommendations:
        synthesis.add_recommendation(item)

    # STAGE 4: Human review

    print("\n--- STAGE 4: HUMAN REVIEW ---")
    print("1. Accept")
    print("2. Reject")
    print("3. Needs more research")

    choice = input(
        "Select decision (1/2/3): "
    ).strip()

    decisions = {
        "1": "accepted",
        "2": "rejected",
        "3": "needs_more_research",
    }

    if choice not in decisions:
        raise ValueError(
            "Invalid human review selection"
        )

    notes = input(
        "Enter human review notes: "
    ).strip()

    synthesis.record_human_decision(
        decisions[choice],
        notes
    )

    # STAGE 5: Integrity-protected report

    report = add_integrity_hash(
        synthesis.to_dict()
    )

    if not verify_integrity(report):
        raise ValueError(
            "Report integrity verification failed"
        )

    # Save report

    output_dir = Path("sessions")

    output_dir.mkdir(
        parents=True,
        exist_ok=True
    )

    output_file = output_dir / (
        f"{coordinator.session.session_id}.json"
    )

    output_file.write_text(
        json.dumps(
            report,
            indent=2,
            ensure_ascii=False
        ),
        encoding="utf-8"
    )

    # Completion message

    print("\n================================")
    print("COLLABORATION SESSION COMPLETED")
    print("================================")

    print(
        f"Session ID: {coordinator.session.session_id}"
    )

    print(
        f"Human decision: {synthesis.human_decision}"
    )

    print(
        f"Report saved to: {output_file}"
    )

    print(
        "SHA-256 integrity hash: "
        f"{report['integrity_hash']}"
    )

    print(
        "Integrity verification: "
        f"{verify_integrity(report)}"
    )


if __name__ == "__main__":

    try:
        run_session()

    except KeyboardInterrupt:
        print("\nSession interrupted.")

    except Exception as error:
        print(f"\nError: {error}")
