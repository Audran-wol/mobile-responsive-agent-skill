# Publish and install through `npx skills`

## 1. Create the repository

Recommended repository name:

```text
audrantechlab/mobile-responsive-agent-skill
```

Push this package to the repository root. Keep the skill at:

```text
skills/mobile-responsive-design/SKILL.md
```

The open Skills CLI discovers the common `skills/<name>/SKILL.md` layout.

## 2. Validate locally

```bash
python skills/mobile-responsive-design/scripts/validate_skill.py
npx skills add . --list
npx skills add . --skill mobile-responsive-design --agent claude-code
```

## 3. Tag the first release

```bash
git add .
git commit -m "feat: mobile responsive skill"
git tag v1.0.0
git push origin main --tags
```

## 4. Public install command

```bash
npx skills add audrantechlab/mobile-responsive-agent-skill   --skill mobile-responsive-design
```

## 5. Test triggering

Use the queries in `tooling/evals/trigger-cases.json`. Test both relevant and irrelevant prompts. The description must trigger on requests that describe mobile problems without using the word “responsive,” while avoiding unrelated native-app or backend work.

## 6. Maintenance

- Add accepted decisions to `governance/rule-registry.json` and an exemplar.
- Add failures discovered in real projects to the application evals.
- Re-run tests when browser behavior, WCAG guidance, or framework APIs change.
- Keep the core `SKILL.md` concise and move detailed material into references.
