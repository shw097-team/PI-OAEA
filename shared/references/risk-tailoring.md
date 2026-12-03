# Risk tailoring (minimum sufficient control)

| Signal | Control |
|---|---|
| Read-only analysis, docs | source hashes, one review |
| Reversible local code | scoped write, targeted tests, rollback note |
| Shared interface or schema | compatibility tests, versioning, affected regressions |
| Permission, secret, network | explicit policy, enforcement readback, negative tests |
| Irreversible or external effect | admission, isolation, rollback, independent review |

Do not add a governance layer to compensate for a missing control. Do not lower
a control because the task looks small; lower the *documentation*, not the
evidence for the claims you make.