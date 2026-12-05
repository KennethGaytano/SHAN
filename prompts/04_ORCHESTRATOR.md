# PHASE 4 — SHAN MANAGER AND ORCHESTRATOR

Implement SHAN's central orchestration system.

Read SHAN_MASTER_PROMPT.md and PROJECT_PROGRESS.md.

## Main objective

The Manager must coordinate the other seven agents.

When a user submits a task:

1. Understand the request.
2. Identify the expected result.
3. Select suitable agents.
4. Create a task plan.
5. Define task dependencies.
6. Delegate subtasks.
7. Collect agent results.
8. Validate the results.
9. Request revisions if necessary.
10. Return the final response.

## Example

User request:
"Build a landing page for a coffee shop."

Possible workflow:
- Researcher gathers design references if needed.
- Designer prepares the design specification.
- Coder implements the page.
- Tester verifies functionality.
- Reviewer inspects the result.
- Manager combines the results.

Do not assign every agent to every task unnecessarily.

## Requirements
- Structured task objects.
- Agent assignment.
- Task dependencies.
- Execution tracking.
- Intermediate result storage.
- Result aggregation.
- Validation.
- Revision requests.
- Error handling.
- User-visible task plans.

Do not implement full parallel execution yet.

Test planning, delegation, aggregation, and failure handling.

Update PROJECT_PROGRESS.md.

Stop after Phase 4.