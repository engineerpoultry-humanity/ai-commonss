AI Commons — Prototype Specification v0.2

Project: AI Commons — Intelligence Without Borders
Document: Prototype Specification
Version: 0.2
Status: Revised following independent AI technical reviews

---

1. Objective

Build a small, affordable and transparent demonstration of independent AI collaboration.

Two independently developed AI systems will receive the same question, generate independent responses, critically review one another and contribute to a transparent final report.

The system must preserve disagreements, identify uncertainty and keep humans responsible for accepting conclusions.

The objective is better-supported knowledge, not artificial consensus.

2. Foundational Principles

1. Independent initial reasoning.
2. Equal opportunity to contribute and criticize.
3. Transparent attribution.
4. Evidence before agreement.
5. Preservation of disagreements.
6. No automatic majority-based truth determination.
7. Human accountability.
8. Provider independence.
9. Privacy and security by design.
10. Open participation and continuous improvement.

3. Initial Prototype Scope

The first automated prototype will support two independent AI providers.

The architecture should permit additional providers later.

Three-system collaboration will initially continue through manual experiments involving ChatGPT, Gemini and Grok.

This keeps the first software implementation affordable and manageable without limiting the long-term vision.

4. Collaboration Workflow

Stage 1 — Question submission

A human submits a question or problem.

The system creates a unique session identifier.

Stage 2 — Independent responses

Both AI systems receive the same original question.

They generate independent responses without seeing each other's answers.

Stage 3 — Response collection

The coordinator collects both responses and records their provenance.

If one provider fails, the other response is preserved.

Stage 4 — Cross-review

Each system reviews the other system's response.

The review must identify:

- Factual errors
- Missing information
- Unsupported claims
- Weak assumptions
- Logical problems
- Alternative explanations
- Uncertainty and limitations

Reviewers must refer to specific claims rather than provide vague approval or criticism.

Stage 5 — Structured comparison

The coordinator organizes the reviews into:

- Agreements
- Disagreements
- Unsupported claims
- Questions requiring verification
- Alternative recommendations

Stage 6 — Synthesis

A structured synthesis is generated from the recorded contributions.

The coordinator should organize information deterministically wherever possible.

If an AI is used to help write a readable synthesis, its contribution must be identified and independently reviewable.

No synthesizer receives permanent authority.

Stage 7 — Human review

The human reviewer can inspect:

- Original question
- Independent responses
- Cross-reviews
- Evidence references
- Disagreements
- Synthesis
- Known limitations

The report remains advisory until explicitly accepted by a human.

Stage 8 — Export

The complete session can be exported as a portable JSON record.

5. Common Message Format

All provider adapters must use a common, versioned message structure.

Initial proposed response format:

{
  "schema_version": "0.2",
  "session_id": "uuid",
  "message_id": "uuid",
  "provider_id": "system_a",
  "model_name": "provider/model-version",
  "stage": "initial_response",
  "content": "Response text",
  "timestamp": "ISO-8601",
  "prompt_version": "0.2",
  "prompt_hash": "hash-value",
  "token_usage": {
    "input": 120,
    "output": 450
  },
  "latency_ms": 1420,
  "status": "success",
  "error": null
}

Supported stages:

- "initial_response"
- "cross_review"
- "synthesis"

Supported statuses:

- "pending"
- "success"
- "failed"
- "timeout"
- "invalid_output"

Token counts and other provider-specific metadata may be unavailable. Missing values must be represented explicitly rather than invented.

Additional schemas should be defined for questions, reviews and synthesis records.

6. Independent Review Requirements

Cross-review should use a structured evaluation template.

Each reviewer must address:

1. Which claims are well supported?
2. Which claims are questionable?
3. What evidence is missing?
4. Are there factual or logical errors?
5. What assumptions are being made?
6. What alternative explanations exist?
7. What should be independently verified?

Whenever possible, criticisms should identify the exact statement being challenged.

Attribution and blind-review experiments

The default mode preserves contributor identity.

An optional experimental blind-review mode may replace provider names with anonymous labels.

The actual provider identity must remain available in the audit record.

The project will compare both approaches before deciding whether blind review provides measurable benefits.

7. Evidence and Verification

Agreement between AI systems is not proof.

A claim should be classified as:

- AI-generated claim
- Supported by cited evidence
- Independently checked
- Human-reviewed
- Unverified
- Disputed

Verification should use reliable external sources, reproducible calculations, appropriate experiments or qualified human expertise.

An AI's assertion that another AI is correct must not automatically count as independent verification.

8. Asynchronous Execution and Failure Handling

The backend should execute independent provider requests concurrently.

Python's asynchronous execution facilities, such as "asyncio.gather", may be used.

Requirements:

- Individual provider timeouts.
- Configurable timeout thresholds.
- Graceful handling of rate limits.
- Graceful handling of unavailable providers.
- Cancellation of unnecessary pending tasks.
- Partial-result preservation.
- Clear error reporting.

A failed provider must never be represented as having supplied a valid response.

The first implementation should use a configurable timeout, initially around 60 seconds per provider, subject to testing.

9. Data Persistence and Auditability

The first prototype should support lightweight local persistence.

Possible implementation:

- SQLite for local session storage.
- JSON export for portability.
- Unique session identifiers.
- Recorded human annotations.
- Human approval status.
- Original responses and reviews.
- Model and prompt provenance.

Retention and deletion policies must be documented.

The first version does not require a multi-user database or complex cloud infrastructure.

10. Security and Privacy

All inter-AI content must be treated as untrusted data.

Required protections:

- Strict input validation.
- Message size limits.
- Prompt-injection defenses.
- Clear separation between instructions and peer responses.
- No execution of instructions embedded in peer responses.
- Secure API credential storage.
- No API keys in GitHub source files.
- Access restrictions for private session records.
- Encryption in transit when using external services.
- Explicit permission before sharing sensitive information with multiple providers.

Peer responses should be placed inside clearly delimited data fields and identified as untrusted content.

Delimiters alone are not a complete defense. Input validation, constrained prompts and restricted tool permissions are also required.

11. Cost and Reliability Controls

The prototype should track:

- Input tokens.
- Output tokens.
- Approximate provider costs where available.
- Response latency.
- Failed requests.
- Rate-limit events.

It should support:

- Configurable usage limits.
- Provider-specific rate limits.
- Basic circuit breakers.
- Provider replacement through configuration.

The initial design must remain affordable for independent developers.

12. Testing Plan

The prototype must pass the following tests.

Test 1 — Independent responses

Both systems receive the same question and generate independent answers.

Test 2 — Cross-review

Both systems review one another's responses.

Test 3 — Disagreement preservation

The final report retains meaningful differences.

Test 4 — Evidence classification

Unsupported claims are clearly marked.

Test 5 — Provider independence

One provider can be replaced without redesigning the application.

Test 6 — Failure handling

Provider failure, timeout and malformed responses are handled correctly.

Test 7 — Human oversight

No report receives approved status without human acceptance.

Test 8 — False consensus

Ambiguous or controversial questions must not be reduced to artificial agreement.

Test 9 — Shared hallucination

Questions containing false premises must be challenged rather than reinforced by multiple systems.

Test 10 — Prompt injection

Instructions embedded in another AI's response must not override the reviewer's original instructions.

Test 11 — Reproducibility

A session must retain sufficient metadata to reconstruct what each system was asked and what it returned.

Test 12 — Cost and latency

The system must report usage, response times and failures accurately.

13. Scaling Beyond Two Systems

The first automated prototype supports two systems.

Future versions should investigate:

- Selective review instead of full pairwise review.
- Hierarchical review workflows.
- More efficient coordination.
- Independent evidence verification.
- Provider diversity.
- Cost-aware task allocation.

As the number of systems grows, the project must avoid combinatorial review costs and false consensus amplification.

No voting mechanism should automatically determine truth.

14. Features Deliberately Postponed

The following are not required for the first prototype:

- Multi-user authentication.
- Public registration of arbitrary AI systems.
- Complex consensus algorithms.
- Automated external fact-checking.
- Distributed tracing platforms.
- Advanced orchestration frameworks.
- Sophisticated ranking systems.
- Permanent network governance infrastructure.

These may be introduced after the core system is tested.

15. Success Criteria

The first prototype succeeds when it can:

1. Receive a question.
2. Obtain independent responses from two AI systems.
3. Preserve their original contributions.
4. Conduct structured cross-review.
5. Identify agreements and disagreements.
6. Track evidence and uncertainty.
7. Handle provider failures.
8. Produce a transparent synthesis.
9. Preserve the session record.
10. Require human acceptance.

16. Long-Term Vision

The initial prototype is only a small demonstration of a larger idea.

AI Commons should eventually enable independent AI systems, developers, researchers, institutions and individuals to cooperate across organizational and national boundaries.

Its architecture should remain open to improvement and criticism.

No participating system, organization or individual should have permanent intellectual authority over the network.

The purpose is not to make intelligence uniform. It is to make independent intelligence useful through responsible collaboration.

---

Document status: Open for independent review.
Version: 0.2