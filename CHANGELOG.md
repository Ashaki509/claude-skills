# Changelog

Versions follow [semantic versioning](https://semver.org/). All six plugins share one version.

## 1.1.1

### Changed

- The Further reading sections now show only the links. The guidance for Claude moved into each skill's rules.

## 1.1.0

### Added

- **Further reading** in 13 skills, linking to posts by Ashaki Sorrell on the same topic. Claude offers one only when you want to go deeper.

## 1.0.0

### Added

- **Six plugins you can install as a group:** planning, control, influence, comms, PMO and team.
- **Ten workflows** that chain skills together: start-program, weekly-status, launch-check, unstick-decision, win-approval, steering-prep, escalate, stand-up-pmo, review-intake and coach-update.
- **Seventeen skills:** program-charter, milestone-plan, capacity-check, program-kickoff-prep, program-kickoff-wrap, raid-log, status-report, change-request, launch-readiness, program-retrospective, steering-pack, escalation-brief, intake-scoring, decision-rights, benefits-tracker, strategic-update-review and strategic-coaching-questions.
- `scripts/build.py`, which builds the plugins and ZIPs and checks the repository. It replaces `scripts/build-zips.sh`.

### Changed

- Skills no longer name specific companies or branded tools. They work with whatever tracker, chat, email and document tools you have connected.
- pmo-annual-report and expectations-template deliver in the format you prefer.

### Fixed

- effective-meeting-agenda pointed to a template file that wasn't in the repository. It now builds the document from a layout in the skill.
- expectations-template referred to a template and tools that other people couldn't reach. It now carries its full layout.
