# Adapted method: requirement grilling and domain modelling

Status: `ADAPTED_METHOD_REFERENCE — UNPINNED_NOT_ADOPTED`. Origin: Matt Pocock's
public skills (`grilling`, `domain-modeling`). This note paraphrases the method;
it is not a copy of the upstream text, and the upstream commit/licence must be
pinned before any T06 adoption claim.

## Grilling

- Ask only questions whose answers change scope, acceptance or risk.
- One question at a time; offer a concrete default for reversible details.
- Use the user's existing answers; never re-ask supplied information.
- Stop grilling when the remaining ambiguity is reversible or delegated.

## Domain modelling

- Name the entities, their verbs and the invariants the user cares about.
- Separate the model from the transport (file, CLI, chat).
- Record the vocabulary in the baseline so later artefacts use the same words.

## Do not

- Do not run the interactive grill-with-docs entry point.
- Do not let the method create a second specification or ticket store.
- Do not turn a preference into a MUST.