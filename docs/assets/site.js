(function(){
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
      var base = ".\\scripts\\install.ps1";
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
      "git clone https://github.com/liujunnbb-star/AgentSkills.git && cd AgentSkills\n" + buildInstallCommand();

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
