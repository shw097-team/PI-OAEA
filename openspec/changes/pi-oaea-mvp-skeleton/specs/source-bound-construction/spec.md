## ADDED Requirements

### Requirement: Construction status preserves original authority

The construction projection SHALL reference the original MP and walking-skeleton
acceptance IDs, without changing their applicability or thresholds. This is a
derived management projection of MP §2.3 and §4.2, not new product acceptance.

#### Scenario: Required Host prerequisite is unavailable

- **WHEN** actual native PEP startup fails before the diagnostic script executes
- **THEN** dependent T01/T02 exits and T03–T05 construction remain HOLD
- **AND** immutable sentinels are not reported as successful deny evidence

#### Scenario: Independent safe work remains possible

- **WHEN** a prerequisite blocks only dependent construction
- **THEN** source review, tool diagnostics and authorized evidence delivery may continue
- **AND** their success does not promote the engineering claim

### Requirement: Complete source denominator is retained

The projection SHALL retain A01–A14, TST-01–TST-36 and CR-01–CR-22 with explicit
status and evidence. This projects walking-skeleton §6.7–6.9 and MP §4.2.

#### Scenario: A product test was not run

- **WHEN** only preflight evidence exists
- **THEN** the product test remains NOT_EXECUTED or HOLD as applicable
- **AND** the test is not silently replaced by a smoke, marker or N/A
