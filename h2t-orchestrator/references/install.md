# Cài đặt Codex trên macOS

## 1. Cài skill điều phối
Tải skill.zip vào Downloads, sau đó chạy:

```sh
mkdir -p "$HOME/.agents/skills"
tmpdir=$(mktemp -d)
unzip -q "$HOME/Downloads/skill.zip" -d "$tmpdir"
if [ -e "$HOME/.agents/skills/h2t-orchestrator" ]; then
  echo 'Existing installation: review and back up before replacing.'
else
  cp -R "$tmpdir/h2t-orchestrator" "$HOME/.agents/skills/"
fi
```

Use ~/.agents/skills for current Codex user-scope installations. Older versions may use ~/.codex/skills; consult your version rather than duplicating both. Restart Codex. Keep existing H2T Design System and Unslop; do not overwrite config.toml, auth files, API provider or model settings.

## 2. Cài nguồn bên ngoài theo nhóm
Prerequisites: git, Node.js/npm and Codex. Inspect the CLI and repository first. Run each discovery command, inspect the source, then install only the desired skill names as displayed by the CLI:

```sh
npx skills --help
npx skills add https://github.com/anthropics/skills --list
npx skills add https://github.com/anthropics/skills --agent codex --global --skill frontend-design --skill mcp-builder
npx skills add https://github.com/vercel-labs/agent-skills --list
npx skills add https://github.com/vercel-labs/agent-skills --agent codex --global --skill web-design-guidelines
npx skills add https://github.com/greensock/gsap-skills --list
npx skills add https://github.com/greensock/gsap-skills --agent codex --global --skill gsap-core --skill gsap-timeline --skill gsap-performance
```

For all remaining rows in catalog.md, repeat the same list/select pattern. If --list fails or there is no SKILL.md, follow the reviewed upstream instructions instead. Awesome Design MD: read selected reference and adapt into the project DESIGN.md; don't install the entire reference collection as a skill. Agent Browser and Playwright may need separate browser binaries and CLI; check official instructions and install only when needed. No API keys required for the orchestrator itself. Cloudflare offers a native plugin, but use skills-only installation unless you explicitly want MCP access. Do not authorize external services just to load guidance.

Before installation inspect SKILL.md, bundled scripts, license, dependencies and repository commit. Record approved revisions in a local lock file; avoid automatic updates. No --all or --yes by default. If your CLI uses different flags, consult its help. Keep existing project skills intact and avoid duplicate names.

## 3. Tự động áp dụng với AGENTS.md
Append the following to each H2T project's existing AGENTS.md after reviewing conflicts; do not replace existing instructions. For all projects you may append the conditional rule to ~/.codex/AGENTS.md instead.

```md
## H2T development workflow
For H2T projects, use $h2t-orchestrator for implementation, design, debugging, review and release tasks. Read the applicable project instructions first. Select only relevant installed skills; do not silently install additional tools. Preserve H2T Design System, Unslop and project-specific DESIGN.md references. Report real test results and blockers. Never change unrelated provider configuration or deploy to production without approval.
```

## 4. Smoke test
Open your project in terminal, then run `codex`. Invoke `$h2t-orchestrator` explicitly in a new session. Ask: “Kiểm tra dự án hiện tại, liệt kê skill có thể sử dụng, đề xuất route cho một tính năng mới. Chưa chỉnh sửa code.” Verify that it reports only genuinely available skills and respects the no-write request. Next, test one small feature and inspect the diff and test report.

## 5. Emil Kowalski integration (v1.1)
Review the source and select Codex / Global and only desired skills in the installer. Official upstream command:

```sh
npx skills@latest add emilkowalski/skills
```

For a v1.0 upgrade, back up the existing orchestrator outside the skills discovery directories before replacing it with the complete v1.1 folder. Do not overwrite other skills or provider settings.

## Upgrade from v1.1 to v1.2
Back up the existing h2t-orchestrator directory outside the skill discovery root. Extract the new ZIP into a temporary directory, inspect it, then replace only h2t-orchestrator. Keep other installed skills and existing AGENTS.md/config.toml unchanged. Restart Codex and invoke $h2t-orchestrator. No new external repository is required for v1.2.

## Upgrade from v1.2 to v1.3
Back up and replace only the orchestrator directory as above; restart Codex. No new upstream skill required. In a project, ask `$h2t-orchestrator Khoi tao Project Intelligence cho repo nay; chi tao tai lieu, khong sua code ung dung.` Review generated notes and git diff. In another session request a read-only resume assessment and verify it checks current branch and changes.

## v1.4 multi-agent usage
Restart Codex after replacing the backed-up orchestrator directory. Invoke `$h2t-orchestrator` with a feature and ask for Multi-Agent Engineering. The skill detects available delegation tools; it does not enable them or change your provider configuration. If no delegation tool is available, it follows the same role contracts sequentially. No new third-party skill is required for this update.

## v1.5 MCP Gateway
Back up and replace only the orchestrator as in prior upgrades. No new external skill is mandatory and no MCP server is installed by this archive. Restart Codex. Ask `$h2t-orchestrator Audit MCP integrations for this repository; read-only; list only configured tools and propose a least-privilege pilot.` Review the proposal. If implementing a server later, follow official SDK/client documentation, use staging credentials and obtain explicit approval before adding a connection or changing config.toml. The registry example is not a Codex config file; never paste it into config.toml.
