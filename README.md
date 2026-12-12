# Optimize AI v3 — installation and pilot
No dependencies for instruction-only use. Optional quota calculator uses Python 3 standard library. No API keys or paid services required.
- Claude: if custom skill upload is enabled, upload the ZIP containing the optimize-ai folder. Otherwise paste SKILL.md into supported project/global instructions and attach relevant references as needed. Duet may not support custom skills; use its supported instructions if available. Organization policy controls access.
- Codex: extract the folder into a supported skills directory (for example ~/.agents/skills/optimize-ai if supported by your installed version); restart/reload and invoke the skill by its host-supported syntax. Verify discovery before relying on it.
- ChatGPT/Gemini: use supported custom instructions/project files or skill import where available; paste core and relevant reference if no skill loader. /optimize is a text trigger, not guaranteed native command.
Actual model switching, independent model calls, quota enforcement, scheduler control and registry refresh require host capabilities or a separately authorized engine. This package does not implement those integrations. No live provider tests or installation performed.

Pilot: start at weekly reset; record daily usage screenshot and completed accepted tasks by complexity, including credits. Compare equivalent workloads and quality with baseline. Aim for <=80% weekly use and zero additional spend; targets not guarantees. Use scripts/quota.py --used 79 --days 3 --reserve 5 for advisory remaining daily budget. Use pilot.csv to record measurements. Keep company data within approved systems.

## License
MIT. See LICENSE.
