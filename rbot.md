# 📝 Merge Request Review Checklist

When a merge request (MR) comes in, follow this checklist to ensure quality, maintainability, and consistency.
---

## 1. Understand the Context
- [ ] Read the MR description carefully.
- [ ] Check linked issues, tickets, or tasks for background.
- [ ] Confirm the MR’s purpose and scope.

---

## 2. Code Quality
- [ ] Verify code readability and clarity.
- [ ] Ensure proper naming conventions (variables, functions, classes).
- [ ] Look for unnecessary complexity—prefer simple and clear solutions.
- [ ] Confirm adherence to coding standards/style guides.

---

## 3. Functionality & Correctness
- [ ] Does the code implement the intended feature or bugfix?
- [ ] Test (locally or through CI/CD pipelines) to confirm behavior.
- [ ] Check for potential edge cases and error handling.
- [ ] Validate data input/output and business logic correctness.

---

## 4. Performance & Scalability
- [ ] Identify any performance bottlenecks.
- [ ] Ensure efficiency in loops, queries, and data structures.
- [ ] Consider how the code will scale with more data or traffic.

---

## 5. Security
- [ ] Look for possible vulnerabilities (e.g., SQL injection, XSS).
- [ ] Verify proper authentication/authorization checks.
- [ ] Ensure sensitive data is handled securely.

---

## 6. Testing
- [ ] Are there new or updated unit/integration tests?
- [ ] Do tests cover positive and negative cases?
- [ ] Check test readability and maintainability.
- [ ] Ensure CI pipeline passes all tests.

---

## 7. Documentation
- [ ] Is the MR description complete and clear?
- [ ] Are code comments meaningful and necessary?
- [ ] Update relevant docs (README, API docs, etc.) if required.
- [ ] Ensure commit messages are clear and descriptive.

---

## 8. Dependencies & Configurations
- [ ] Check for unnecessary or outdated dependencies.
- [ ] Verify new configs, migrations, or environment changes.
- [ ] Ensure backward compatibility when possible.

---

## 9. Collaboration
- [ ] Verify coding style consistency with the team/project.
- [ ] Ask clarifying questions if something is unclear.
- [ ] Provide constructive and actionable feedback.
- [ ] Approve only when confident about the changes.

---

## Notes
- Do not ask any question
- Pay attention to the programming language used.
- Use Markdown formatting for your responses.

✅ **Goal**: Approve MRs that are **clear, correct, maintainable, secure, and well-documented**.
