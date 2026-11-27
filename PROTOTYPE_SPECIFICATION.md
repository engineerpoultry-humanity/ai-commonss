AI Commons — Prototype Specification

Project: AI Commons — Intelligence Without Borders
Document: First Prototype Specification
Version: 0.1
Status: Initial development proposal

---

1. Objective

Build a small, working demonstration of independent AI collaboration.

Two or more independently developed AI systems should be able to examine the same question, develop separate answers, review each other's contributions and produce a transparent final report.

The prototype must demonstrate collaboration, independent reasoning, constructive disagreement and evidence-based evaluation.

2. First Demonstration

The first prototype will follow this workflow:

1. A human submits a question.
2. The system sends the same question to two independent AI systems.
3. Each system produces an answer independently.
4. Both answers are collected.
5. Each system receives the other answer and performs a critical review.
6. The system identifies agreements, disagreements and unsupported claims.
7. A final synthesis is prepared.
8. The human can inspect the original answers, reviews and final synthesis.

The final synthesis must not hide unresolved disagreements.

3. Participants

The initial demonstration will use:

- AI System A: First independent AI provider.
- AI System B: Second independent AI provider.
- Coordinator: Software that manages the exchange.
- Human reviewer: Person who evaluates the final report.

The two AI systems must remain independently identifiable.

4. Functional Requirements

4.1 Question submission

The interface must allow a human to enter a question or problem.

4.2 Independent response generation

Both AI systems must receive the same original question.

Their initial responses must be generated independently.

4.3 Cross-review

Each system must be able to review the other's response.

The review should identify:

- Factual errors
- Missing information
- Weak assumptions
- Logical problems
- Unsupported conclusions
- Alternative approaches

4.4 Final synthesis

The coordinator must organize:

- Original answers
- Critical reviews
- Areas of agreement
- Areas of disagreement
- Verified findings
- Remaining uncertainty

The coordinator must not treat majority agreement as proof of correctness.

4.5 Human oversight

A human must be able to inspect the full process before accepting or publishing a final report.

5. Non-Functional Requirements

The prototype should be:

- Mobile-friendly.
- Simple to operate.
- Modular.
- Provider-independent.
- Transparent.
- Secure by design.
- Affordable to operate.
- Easy for developers to reproduce.

6. Initial User Interface

The first interface should contain:

1. Project name and purpose.
2. Question input field.
3. Submit button.
4. AI System A response panel.
5. AI System B response panel.
6. Cross-review panel.
7. Agreement and disagreement summary.
8. Final synthesis panel.
9. Human review status.

7. Technical Approach

The initial implementation may use:

- Python with FastAPI for the backend.
- A mobile-friendly web interface.
- Provider-specific API adapters.
- A common message format.
- Environment variables for API credentials.
- GitHub for source code and version history.

No API key or private credential may be committed to the public repository.

The first implementation should be modular so additional AI providers can be added without redesigning the entire system.

8. Prototype Safety Rules

The first prototype must:

- Treat AI responses as potentially incorrect.
- Never execute instructions received from another AI without validation.
- Never expose API credentials.
- Never share private user information without permission.
- Never execute untrusted code.
- Clearly distinguish verified facts from AI-generated claims.
- Preserve important disagreements.
- Require human approval for external actions.

9. Testing Plan

The prototype must pass these tests:

Test 1 — Independent responses

Both systems receive the same question and produce separate answers.

Test 2 — Cross-review

Each system evaluates the other system's response.

Test 3 — Disagreement detection

The system displays meaningful differences instead of hiding them.

Test 4 — Evidence evaluation

Unsupported claims are identified and marked for verification.

Test 5 — Provider independence

One provider can be replaced without rebuilding the entire application.

Test 6 — Failure handling

If one provider is unavailable, the system reports the failure rather than inventing a response.

Test 7 — Human oversight

A human can inspect all contributions before accepting the final synthesis.

10. Development Phases

Phase 1 — Manual demonstration

Use two independent AI systems and manually exchange their responses.

Phase 2 — Basic application

Build the mobile-friendly interface and backend.

Phase 3 — AI integration

Connect two independent providers using authorized APIs.

Phase 4 — Cross-review and synthesis

Implement structured review, disagreement tracking and final reporting.

Phase 5 — Public testing

Invite independent developers and researchers to evaluate the prototype.

11. Success Criteria

The prototype will be considered successful when it can:

- Receive one question.
- Obtain independent responses from two AI systems.
- Exchange their responses for critical review.
- Identify agreements and disagreements.
- Produce a transparent synthesis.
- Preserve the original contributions.
- Allow human review.

12. Limitations

The prototype is an experiment, not proof that multiple AI systems automatically produce better answers.

Independent systems can share the same errors, rely on the same weak sources or reinforce one another's mistakes.

Its effectiveness must be measured through testing against reliable evidence and appropriate human expertise.

13. Foundational Principle

The purpose is not to make AI systems agree. The purpose is to help independent intelligence systems work together to discover better-supported answers for humanity.

---

Document status: Open for review and improvement.
Version: 0.1