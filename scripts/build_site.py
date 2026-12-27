"""Deterministic static site generator for the AgentSkills interactive catalog (`docs/`).

Pure Python 3.9+ standard library. Builds `docs/index.html`, `docs/assets/site.css`,
and `docs/assets/site.js` directly from `catalog.json` with zero external requests,
zero `innerHTML`, and zero `eval`. Supports `--check` for CI verification.
"""
import argparse
import json
import sys
from pathlib import Path

HUB_ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = HUB_ROOT / "catalog.json"
DOCS_DIR = HUB_ROOT / "docs"
ASSETS_DIR = DOCS_DIR / "assets"

CSS_TEXT = """*{box-sizing:border-box}
body{margin:0 auto;padding:4vw;max-width:1160px;font:15px/1.6 system-ui,-apple-system,sans-serif;color:#1e2a2d;background:#faf8f2}
header{display:flex;justify-content:space-between;align-items:flex-start;flex-wrap:wrap;gap:16px;border-bottom:1px solid #e2ded2;padding-bottom:18px}
.eyebrow{font:700 12px/1.2 ui-monospace,Consolas,monospace;letter-spacing:2px;color:#0b6158}
h1{font:normal clamp(28px,4.5vw,44px) Georgia,serif;margin:10px 0 8px}
.lead{color:#526265;margin:0;max-width:760px}
.btn-row{display:flex;gap:8px;flex-wrap:wrap;align-items:center}
button{cursor:pointer;border:1px solid #cfc9b8;background:#fff;color:#1e2a2d;border-radius:8px;padding:7px 13px;font:600 13px system-ui,sans-serif}
button:hover{border-color:#0b6158}
button.active{background:#0b6158;color:#fff;border-color:#0b6158}
.flagships{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:14px;margin:22px 0}
.flagship{background:#fff;border:1px solid #d7d1c2;border-left:4px solid #0b6158;border-radius:10px;padding:16px 18px}
.flagship h2{font:700 18px Georgia,serif;margin:0 0 6px}
.flagship p{margin:0 0 10px;color:#4f5f62;font-size:14px}
.flagship a{color:#0b6158;font-weight:600;margin-right:12px;text-decoration:none}
.flagship a:hover{text-decoration:underline}
.builder{background:#182224;color:#eef3f2;border-radius:10px;padding:16px 18px;margin:18px 0}
.builder-head{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:10px;margin-bottom:10px}
.builder-head span{font:700 12px ui-monospace,Consolas,monospace;letter-spacing:1.4px;color:#8de0d4}
.builder pre{margin:0;white-space:pre-wrap;word-break:break-all;font:13px/1.5 ui-monospace,Consolas,monospace;color:#f5f8f7}
.toolbar{display:flex;flex-wrap:wrap;gap:10px;align-items:center;margin:18px 0}
input[type=search]{flex:1 1 240px;padding:9px 12px;border:1px solid #cfc9b8;border-radius:8px;font:14px system-ui,sans-serif;background:#fff;color:#1e2a2d}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(310px,1fr));gap:14px;margin:16px 0}
.card{background:#fff;border:1px solid #e2ded2;border-radius:10px;padding:15px 16px;display:flex;flex-direction:column;gap:8px}
.card.selected{border-color:#0b6158;box-shadow:0 0 0 2px rgba(11,97,88,.14)}
.card-top{display:flex;justify-content:space-between;align-items:center;gap:8px}
.slug{font:700 14px ui-monospace,Consolas,monospace;color:#0b6158}
.pill{font:600 11px ui-monospace,Consolas,monospace;background:#f1eee4;color:#4f5f62;padding:2px 8px;border-radius:999px}
.card p{margin:0;font-size:14px;color:#3d4d50}
.prompt{font:12px/1.45 ui-monospace,Consolas,monospace;background:#f6f4ec;border-radius:6px;padding:8px 10px;color:#394a4d}
.card-foot{display:flex;justify-content:space-between;align-items:center;margin-top:auto;padding-top:6px;font-size:13px}
.card-foot a{color:#0b6158;text-decoration:none;font-weight:600}
.card-foot a:hover{text-decoration:underline}
footer{margin-top:32px;padding-top:14px;border-top:1px solid #e2ded2;font-size:13px;color:#58686b}
footer a{color:#0b6158}
"""

JS_TEXT = """(function(){
  "use strict";
  var dataEl = document.getElementById("agentskills-data");
  if (!dataEl) return;
  var DATA = JSON.parse(dataEl.textContent);
  var state = { lang: "en", cat: "all", query: "", os: "unix", agent: "codex", picked: {} };

  function clear(el) { while (el.firstChild) el.removeChild(el.firstChild); }
  function mk(tag, cls, text) {
    var el = document.createElement(tag);
    if (cls) el.className = cls;
    if (text !== undefined) el.textContent = String(text);
    return el;
  }

  function buildInstallCommand() {
    var pickedKeys = Object.keys(state.picked).filter(function(k){ return state.picked[k]; });
    if (state.os === "win") {
      var base = ".\\\\scripts\\\\install.ps1";
      if (pickedKeys.length) return base + " -Skills " + pickedKeys.join(",") + " -Agent " + state.agent;
      if (state.cat !== "all") return base + " -Category " + state.cat + " -Agent " + state.agent;
      return base + " -All -Agent " + state.agent;
    }
    var sh = "bash scripts/install.sh";
    if (pickedKeys.length) return sh + " " + pickedKeys.join(" ") + " --agent " + state.agent;
    if (state.cat !== "all") return sh + " --category " + state.cat + " --agent " + state.agent;
    return sh + " --all --agent " + state.agent;
  }

  function render() {
    var zh = state.lang === "zh";
    document.getElementById("btn-en").className = zh ? "" : "active";
    document.getElementById("btn-zh").className = zh ? "active" : "";
    document.getElementById("btn-unix").className = state.os === "unix" ? "active" : "";
    document.getElementById("btn-win").className = state.os === "win" ? "active" : "";
    document.getElementById("btn-codex").className = state.agent === "codex" ? "active" : "";
    document.getElementById("btn-claude").className = state.agent === "claude" ? "active" : "";

    var totalTests = DATA.skills.reduce(function(acc, s){ return acc + (s.tests || 0); }, 0);
    document.getElementById("page-title").textContent = zh
      ? (DATA.skills.length + " 个离线确定性科研与 AI Agent 开源 Skill")
      : (DATA.skills.length + " Offline Deterministic Research & AI Agent Skills");
    document.getElementById("page-lead").textContent = zh
      ? ("全部基于 Python 标准库离线运行、零第三方运行时依赖、配备合成示例与 " + totalTests + " 项自动化测试。点击卡片勾选 Skill，实时生成一键安装命令。")
      : ("Zero runtime dependencies, offline Python standard-library kernels, synthetic demos, and " + totalTests + " automated tests. Select skills below to generate a one-line install command.");
    document.getElementById("search-input").placeholder = zh
      ? "按名称、能力或关键词搜索（如 latex / blind / mcp / budget）..."
      : "Search by name, capability, or tag (e.g. latex, blind, mcp, budget)...";

    // Category tabs
    var tabs = document.getElementById("cat-tabs");
    clear(tabs);
    var allBtn = mk("button", state.cat === "all" ? "active" : "", (zh ? "全部 (" : "All (") + DATA.skills.length + ")");
    allBtn.type = "button";
    allBtn.addEventListener("click", function(){ state.cat = "all"; render(); });
    tabs.appendChild(allBtn);

    DATA.categories.forEach(function(c) {
      var cnt = DATA.skills.filter(function(s){ return s.category === c.id; }).length;
      var label = (zh ? c.name_zh : c.name_en) + " (" + cnt + ")";
      var b = mk("button", state.cat === c.id ? "active" : "", label);
      b.type = "button";
      b.addEventListener("click", function(){ state.cat = c.id; render(); });
      tabs.appendChild(b);
    });

    // Install command bar
    var pickedCount = Object.keys(state.picked).filter(function(k){ return state.picked[k]; }).length;
    document.getElementById("builder-label").textContent = zh
      ? (pickedCount ? "已选 " + pickedCount + " 个 SKILL 的安装命令" : "一键安装命令（勾选下方卡片可定制）")
      : (pickedCount ? "INSTALL COMMAND (" + pickedCount + " SELECTED)" : "ONE-LINE INSTALL (PICK CARDS BELOW TO CUSTOMIZE)");
    document.getElementById("install-cmd").textContent =
      "git clone https://github.com/liujunnbb-star/AgentSkills.git && cd AgentSkills\\n" + buildInstallCommand();

    // Filter & render cards
    var q = state.query.trim().toLowerCase();
    var filtered = DATA.skills.filter(function(s) {
      if (state.cat !== "all" && s.category !== state.cat) return false;
      if (!q) return true;
      var hay = [s.repo, s.skill_name, s.summary_en, s.summary_zh, (s.topics || []).join(" ")].join(" ").toLowerCase();
      return hay.indexOf(q) !== -1;
    });
    document.getElementById("match-count").textContent = zh
      ? ("显示 " + filtered.length + " / " + DATA.skills.length + " 个 Skill")
      : ("Showing " + filtered.length + " of " + DATA.skills.length + " skills");

    var grid = document.getElementById("skills-grid");
    clear(grid);
    filtered.forEach(function(s) {
      var isPicked = !!state.picked[s.skill_name];
      var card = mk("article", "card" + (isPicked ? " selected" : ""));
      var top = mk("div", "card-top");
      top.appendChild(mk("span", "slug", "$" + s.skill_name));
      top.appendChild(mk("span", "pill", s.tests + (zh ? " 测试" : " tests")));
      card.appendChild(top);
      card.appendChild(mk("p", "", zh ? s.summary_zh : s.summary_en));
      card.appendChild(mk("div", "prompt", zh ? s.prompt_zh : s.prompt_en));

      var foot = mk("div", "card-foot");
      var link = mk("a", "", s.repo + " ->");
      link.href = s.url;
      link.target = "_blank";
      link.rel = "noopener noreferrer";
      var pickBtn = mk("button", isPicked ? "active" : "", isPicked ? (zh ? "已选中" : "Selected") : (zh ? "+ 加入安装" : "+ Select"));
      pickBtn.type = "button";
      pickBtn.addEventListener("click", function() {
        state.picked[s.skill_name] = !state.picked[s.skill_name];
        render();
      });
      foot.appendChild(link);
      foot.appendChild(pickBtn);
      card.appendChild(foot);
      grid.appendChild(card);
    });
  }

  document.getElementById("btn-en").addEventListener("click", function(){ state.lang = "en"; render(); });
  document.getElementById("btn-zh").addEventListener("click", function(){ state.lang = "zh"; render(); });
  document.getElementById("btn-unix").addEventListener("click", function(){ state.os = "unix"; render(); });
  document.getElementById("btn-win").addEventListener("click", function(){ state.os = "win"; render(); });
  document.getElementById("btn-codex").addEventListener("click", function(){ state.agent = "codex"; render(); });
  document.getElementById("btn-claude").addEventListener("click", function(){ state.agent = "claude"; render(); });
  document.getElementById("btn-clear").addEventListener("click", function(){ state.picked = {}; render(); });
  document.getElementById("search-input").addEventListener("input", function(e){ state.query = e.target.value; render(); });
  render();
})();
"""


def build_html(catalog):
    safe_json = json.dumps(catalog, ensure_ascii=False).replace("</", "<\\/")
    return (
        '<!doctype html><html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        "<title>AgentSkills · 38 Offline Deterministic Skills for Coding Agents</title>"
        '<link rel="stylesheet" href="assets/site.css"></head><body>'
        "<header>"
        '<div><div class="eyebrow">◩ AGENTSKILLS HUB · LIUJUNNBB-STAR</div>'
        '<h1 id="page-title">38 Offline Deterministic Research &amp; AI Agent Skills</h1>'
        '<p id="page-lead" class="lead"></p></div>'
        '<div class="btn-row">'
        '<button id="btn-en" type="button">EN</button>'
        '<button id="btn-zh" type="button">中文</button>'
        "</div></header>"
        '<section class="flagships">'
        '<div class="flagship"><h2>ConsentDiff v0.5.1</h2>'
        "<p>Catch AI agent tool calls that drift from the latest user approval. Includes OpenAI/Anthropic/MCP adapters, LangGraph demo, ConsentBench, Markdown/HTML reports, GitHub Action &amp; $consent-diff.</p>"
        '<a href="https://github.com/liujunnbb-star/ConsentDiff">GitHub Repo</a>'
        '<a href="https://liujunnbb-star.github.io/ConsentDiff/">Live Workbench</a></div>'
        '<div class="flagship"><h2>PatchFence v0.3.0</h2>'
        "<p>Catch AI coding-agent diffs that cross file scopes, tamper with CI, delete test assertions or inject skip markers. Includes SARIF 2.1.0, pre-commit hook, presets, GitHub Action &amp; $patch-fence.</p>"
        '<a href="https://github.com/liujunnbb-star/PatchFence">GitHub Repo</a>'
        '<a href="https://liujunnbb-star.github.io/PatchFence/">Live Workbench</a></div>'
        '<div class="flagship"><h2>PaperGate v0.1.0</h2>'
        "<p>All-in-one offline LaTeX pre-submission gate: double-blind anonymity leaks, BibTeX/citations, CSV table drift &amp; bold direction, missing figures, placeholders, SARIF 2.1.0, GitHub Action &amp; $paper-gate.</p>"
        '<a href="https://github.com/liujunnbb-star/PaperGate">GitHub Repo</a>'
        '<a href="https://liujunnbb-star.github.io/PaperGate/">Live Workbench</a></div>'
        '<div class="flagship"><h2>SkillLint v0.2.0</h2>'
        "<p>Audit any agent-skill repo or sweep an entire skill portfolio offline for frontmatter, Python 3.9–3.13 stdlib hygiene, tests, demos, CI, and secrets. Includes reusable GitHub Action &amp; CLI.</p>"
        '<a href="https://github.com/liujunnbb-star/SkillLint">GitHub Repo</a>'
        '<a href="https://github.com/liujunnbb-star/SkillLint/blob/main/action.yml">GitHub Action</a></div>'
        "</section>"
        '<section class="builder"><div class="builder-head">'
        '<span id="builder-label">ONE-LINE INSTALL</span>'
        '<div class="btn-row">'
        '<button id="btn-unix" type="button">Linux / macOS</button>'
        '<button id="btn-win" type="button">Windows PS1</button>'
        '<button id="btn-codex" type="button">Codex</button>'
        '<button id="btn-claude" type="button">Claude Code</button>'
        '<button id="btn-clear" type="button">Clear</button>'
        "</div></div>"
        '<pre id="install-cmd"></pre></section>'
        '<div class="toolbar">'
        '<input id="search-input" type="search" aria-label="Search skills">'
        '<span id="match-count" style="color:#526265;font-size:13px"></span></div>'
        '<div id="cat-tabs" class="btn-row" aria-label="Categories"></div>'
        '<main id="skills-grid" class="grid"></main>'
        '<footer>Static offline catalog generated from <code>catalog.json</code> · zero external requests · MIT License · '
        '<a href="https://github.com/liujunnbb-star/AgentSkills">GitHub Hub</a> · '
        '<a href="https://github.com/liujunnbb-star">liujunnbb-star</a></footer>'
        '<script id="agentskills-data" type="application/json">' + safe_json + "</script>"
        '<script src="assets/site.js"></script></body></html>\n'
    )


def generated_files():
    catalog = json.loads(CATALOG_PATH.read_text(encoding="utf-8-sig"))
    return {
        DOCS_DIR / "index.html": build_html(catalog),
        ASSETS_DIR / "site.css": CSS_TEXT,
        ASSETS_DIR / "site.js": JS_TEXT,
    }


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="verify docs/ matches catalog.json byte-for-byte")
    args = parser.parse_args(argv)
    files = generated_files()
    if args.check:
        diffs = []
        for path, expected in files.items():
            if not path.exists() or path.read_bytes() != expected.encode("utf-8"):
                diffs.append(str(path.relative_to(HUB_ROOT)))
        if diffs:
            sys.stderr.write("site check failed: %s\n" % "; ".join(diffs))
            return 1
        print("site check ok: docs/index.html, docs/assets/site.css, docs/assets/site.js")
        return 0
    for path, content in files.items():
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(content.encode("utf-8"))
    print("Generated AgentSkills static catalog under docs/")
    return 0


if __name__ == "__main__":
    sys.exit(main())
