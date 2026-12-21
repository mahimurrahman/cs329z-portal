#!/usr/bin/env python3
"""
Builds a fast, dual-mode (file:/// + HTTP/HTTPS) lazy-loaded Visual Learning Website
for Stanford CS 329Z: Engineering AI Agents (Fall 2026) — v4 Editorial Edition.
"""
import argparse, datetime, html as htmllib, json, os, re, shutil, subprocess, urllib.request
from pathlib import Path

OFFICIAL_URL = "https://cs329z.stanford.edu/"
PAPER_VIDEOS_URL = "https://cs329z.stanford.edu/paper-videos.html"
OFFICIAL_ORG_URL = "https://github.com/orgs/cs329z/repositories"
NOTEBOOKLM_URL = "https://notebook.google.com/notebook/fadc5994-9be4-4987-8e0f-b4103c3c6674"
REPO_URL = "https://github.com/bohr109/cs329z-learning-notes"
UA = "Mozilla/5.0 (compatible; CS329Z-Visual-Web-Builder/4.0)"

STAGES = [
    {"id":"stage-1","num":1,"title":"Foundations","badge":"1–2","subtitle":"Agent loops and language models","lectures":[1,2],"color":"#8C1515"},
    {"id":"stage-2","num":2,"title":"Building agents","badge":"3–8","subtitle":"RAG, tools, orchestration, and memory","lectures":[3,4,5,6,7,8],"color":"#007C92"},
    {"id":"stage-3","num":3,"title":"Data and optimization","badge":"9–12","subtitle":"Optimization, trajectories, and data quality","lectures":[9,10,11,12],"color":"#175E54"},
    {"id":"stage-4","num":4,"title":"Evaluation and safety","badge":"13–17","subtitle":"Benchmarks, grading, and guardrails (L14 & L16 video-only)","lectures":[13,14,15,16,17],"color":"#B86200"},
    {"id":"stage-5","num":5,"title":"Coding and proactive agents","badge":"18–19","subtitle":"Software engineering and timely help","lectures":[18,19],"color":"#6B3FA0"},
]

OFFICIAL_REPOS = [
    {"name":"cs329z.github.io","url":"https://github.com/cs329z/cs329z.github.io","description":"Official working page and schedule source for Stanford CS 329Z: Engineering AI Agents.","language":"JavaScript","license":"","category":"Course Site"},
    {"name":"lecture5-frameworks","url":"https://github.com/cs329z/lecture5-frameworks","description":"Follow-along code and notebooks for Lecture 5: Frameworks & Orchestration (DSPy, LangGraph).","language":"Jupyter Notebook","license":"MIT","category":"Lecture Code"},
    {"name":"assignment1-harness","url":"https://github.com/cs329z/assignment1-harness","description":"CS 329Z Fall 2026 Assignment 1 starter repository: Building an Agent Harness.","language":"Python","license":"MIT","category":"Assignment"},
    {"name":"assignment2-evals","url":"https://github.com/cs329z/assignment2-evals","description":"CS 329Z Fall 2026 Assignment 2 starter repository: Building an Evaluation Task.","language":"TeX","license":"Other","category":"Assignment"},
    {"name":"hw2-submissions","url":"https://github.com/cs329z/hw2-submissions","description":"CS 329Z Fall 2026 Assignment 2: student-built evaluation tasks shared for peer review.","language":"HTML","license":"","category":"Peer Review"},
]

OFFICIAL_SCHEDULE = {
    1:{"week":1,"date":"Wed Sep 23","instructors":"Diyi Yang, Michael Ryan, John Yang","slidesUrl":"https://web.stanford.edu/class/cs329z/slides/lecture01.pdf","videoUrl":"https://youtu.be/DGI4vucR71w","codeUrl":"","readings":["Zaharia et al. 'The Shift from Models to Compound AI Systems' (2024)","Weng 'LLM Powered Autonomous Agents' (2023)","Kapoor et al. 'AI Agents That Matter' (TMLR 2025)"]},
    2:{"week":2,"date":"Mon Sep 28","instructors":"Diyi Yang, Michael Ryan, John Yang","slidesUrl":"https://web.stanford.edu/class/cs329z/slides/lecture02.pdf","videoUrl":"https://youtu.be/Vr1NzH8bT44","codeUrl":"","readings":["Vaswani et al. 'Attention Is All You Need' (NeurIPS 2017)","Katharopoulos et al. 'Transformers are RNNs' (ICML 2020)","Rajasekaran et al. 'Effective Context Engineering for AI Agents' (2025)"]},
    3:{"week":2,"date":"Wed Sep 30","instructors":"Diyi Yang, Michael Ryan, John Yang","slidesUrl":"https://web.stanford.edu/class/cs329z/slides/lecture03.pdf","videoUrl":"https://youtu.be/psLc-46GqY0","codeUrl":"","readings":["Lewis et al. 'Retrieval-Augmented Generation' (NeurIPS 2020)","Karpukhin et al. 'Dense Passage Retrieval' (EMNLP 2020)","Khattab & Zaharia 'ColBERT' (SIGIR 2020)"]},
    4:{"week":3,"date":"Mon Oct 5","instructors":"Diyi Yang, Michael Ryan, John Yang","slidesUrl":"https://web.stanford.edu/class/cs329z/slides/lecture04.pdf","videoUrl":"https://youtu.be/s0S38lz6O7M","codeUrl":"","readings":["Schick et al. 'Toolformer' (NeurIPS 2023)","Patil et al. 'Gorilla' (NeurIPS 2024)","Model Context Protocol Specification (2025-06-18)"]},
    5:{"week":3,"date":"Wed Oct 7","instructors":"Diyi Yang, Michael Ryan, John Yang","slidesUrl":"https://web.stanford.edu/class/cs329z/slides/lecture05.pdf","videoUrl":"https://youtu.be/q0Q-Hy8TTps","codeUrl":"https://github.com/cs329z/lecture5-frameworks","readings":["Khattab et al. 'DSPy' (ICLR 2024)","LangChain 'LangGraph Overview'","Arena.ai 'HarnessTax' (2026)"]},
    6:{"week":4,"date":"Mon Oct 12","instructors":"Diyi Yang, Michael Ryan, John Yang","slidesUrl":"https://web.stanford.edu/class/cs329z/slides/lecture06.pdf","videoUrl":"https://youtu.be/JC_pLC5EX_w","codeUrl":"","readings":["Yao et al. 'ReAct' (ICLR 2023)","Schluntz & Zhang 'Building Effective AI Agents' (2024)","Shinn et al. 'Reflexion' (NeurIPS 2023)","Wang et al. 'CodeAct' (ICML 2024)"]},
    7:{"week":4,"date":"Wed Oct 14","instructors":"Diyi Yang, Michael Ryan, John Yang","slidesUrl":"https://web.stanford.edu/class/cs329z/slides/lecture07.pdf","videoUrl":"https://youtu.be/qh5tP6PBZ6U","codeUrl":"","readings":["Sumers et al. 'CoALA' (TMLR 2024)","Packer et al. 'MemGPT' (2023)","Park et al. 'Generative Agents' (UIST 2023)"]},
    8:{"week":5,"date":"Mon Oct 19","instructors":"Diyi Yang, Michael Ryan, John Yang","slidesUrl":"https://web.stanford.edu/class/cs329z/slides/lecture08.pdf","videoUrl":"https://youtu.be/TlX_ft_PQIM","codeUrl":"","readings":["Wu et al. 'AutoGen' (COLM 2024)","Cemri et al. 'Why Do Multi-Agent LLM Systems Fail?' (NeurIPS 2025)","Kim et al. 'Towards a Science of Scaling Agent Systems' (2025)"]},
    9:{"week":5,"date":"Wed Oct 21","instructors":"Diyi Yang, Michael Ryan, John Yang","slidesUrl":"https://web.stanford.edu/class/cs329z/slides/lecture09.pdf","videoUrl":"https://youtu.be/e_m99aR7_3Q","codeUrl":"","readings":["Agrawal et al. 'GEPA' (ICLR 2026)","Opsahl-Ong et al. 'MIPROv2' (EMNLP 2024)","Shao et al. 'DeepSeekMath' (2024)"]},
    10:{"week":6,"date":"Mon Oct 26","instructors":"Ryan Marten, Alex Shaw (Guest)","slidesUrl":"https://web.stanford.edu/class/cs329z/slides/lecture10.pdf","videoUrl":"https://youtu.be/7GW-9ug2nvw","codeUrl":"","readings":["Terminal-Bench project site","Merrill et al. 'Terminal-Bench' (ICLR 2026)"]},
    11:{"week":6,"date":"Wed Oct 28","instructors":"Diyi Yang, Michael Ryan, John Yang","slidesUrl":"https://web.stanford.edu/class/cs329z/slides/lecture11.pdf","videoUrl":"https://youtu.be/HbgZFwWj4vY","codeUrl":"","readings":["Shankar 'Data Flywheels for LLM Applications' (2024)","Tan et al. 'LLMs for Data Annotation and Synthesis' (EMNLP 2024)"]},
    12:{"week":7,"date":"Mon Nov 2","instructors":"Diyi Yang, Michael Ryan, John Yang","slidesUrl":"https://web.stanford.edu/class/cs329z/slides/lecture12.pdf","videoUrl":"https://youtu.be/y2cwbmOy12U","codeUrl":"","readings":["Yang et al. 'SWE-smith' (NeurIPS 2025)","Shankar et al. 'Who Validates the Validators?' (UIST 2024)","Zhou et al. 'LIMA' (NeurIPS 2023)"]},
    13:{"week":7,"date":"Wed Nov 4","instructors":"Diyi Yang, Michael Ryan, John Yang","slidesUrl":"https://web.stanford.edu/class/cs329z/slides/lecture13.pdf","videoUrl":"https://youtu.be/_iVIugwpiUI","codeUrl":"","readings":["Zhu et al. 'Best Practices for Rigorous Agentic Benchmarks' (2025)","Press 'How to Build Good LM Benchmarks' (2024)","Polo et al. 'tinyBenchmarks' (ICML 2024)"]},
    14:{"week":8,"date":"Mon Nov 9","instructors":"Andrew Ng (hosted by Diyi Yang)","slidesUrl":"","videoUrl":"https://youtu.be/aDHf1r6ZZRA","codeUrl":"","readings":[]},
    15:{"week":8,"date":"Wed Nov 11","instructors":"Diyi Yang, Michael Ryan, John Yang","slidesUrl":"https://web.stanford.edu/class/cs329z/slides/lecture15.pdf","videoUrl":"https://youtu.be/J61-q-mk9y0","codeUrl":"","readings":["Grace et al. 'Demystifying Evals for AI Agents' (Anthropic 2026)","Zheng et al. 'LLM-as-a-Judge' (NeurIPS 2023)","Ryan et al. 'AutoMetrics' (ICLR 2026)"]},
    16:{"week":9,"date":"Mon Nov 16","instructors":"Carlos Jimenez, Alexander Wettig (Guest)","slidesUrl":"","videoUrl":"https://youtu.be/heiGKFgvJvk","codeUrl":"","readings":["Jimenez et al. 'SWE-bench' (ICLR 2024)"]},
    17:{"week":9,"date":"Wed Nov 18","instructors":"Diyi Yang, Michael Ryan, John Yang","slidesUrl":"https://web.stanford.edu/class/cs329z/slides/lecture17.pdf","videoUrl":"https://youtu.be/svGRZtwuUs4","codeUrl":"","readings":["Shao et al. 'PrivacyLens' (NeurIPS 2024)","Zhang & Yang 'Searching for Privacy Risks via Simulation' (2025)","OpenAI 'Understanding Prompt Injections' (2025)"]},
    18:{"week":11,"date":"Mon Nov 30","instructors":"Diyi Yang, Michael Ryan, John Yang","slidesUrl":"https://web.stanford.edu/class/cs329z/slides/lecture18.pdf","videoUrl":"https://youtu.be/kx6314HoVPI","codeUrl":"","readings":["Yang et al. 'SWE-agent' (NeurIPS 2024)","Wang et al. 'OpenHands' (ICLR 2025)","Anthropic 'Claude Code Best Practices' (2025)"]},
    19:{"week":11,"date":"Wed Dec 2","instructors":"Diyi Yang, Michael Ryan, John Yang","slidesUrl":"https://web.stanford.edu/class/cs329z/slides/lecture19.pdf","videoUrl":"https://youtu.be/qGPH0rxoBwE","codeUrl":"","readings":["Shaikh et al. 'Creating General User Models' (UIST 2025)","Shaikh et al. 'Learning Next Action Predictors' (2026)","Steinberger 'OpenClaw' (2025)"]},
}

VIDEO_ONLY_LECTURES = {
    14:{"id":"lectures/14-fireside-chat-andrew-ng","lectureNum":14,"title":"Lecture 14: Fireside Chat with Andrew Ng","shortTitle":"Fireside Chat with Andrew Ng","stage":"stage-4","isMain":True,"isVideoOnly":True,"summary":"Video-only Stanford CS 329Z session hosted by Diyi Yang with Andrew Ng covering AI agent engineering, rapid iteration, and building practical agentic systems.","officialUrl":OFFICIAL_URL,"body":"# Lecture 14: Fireside Chat with Andrew Ng\n\n> **Video-only session.** This fireside chat is scheduled on the official Stanford CS 329Z Fall 2026 syllabus without slide decks, so `bohr109/cs329z-learning-notes` does not include a written guide.\n\n## Study Focus\n- Watch the official recording linked from [Stanford CS 329Z](https://cs329z.stanford.edu/).\n- Record 3 engineering takeaways about disciplined iteration, evals, and shipping agentic workflows.\n- Connect insights back to [Lecture 13: Evaluation Fundamentals](13-evaluation-fundamentals-and-benchmark-design.md) and [Lecture 15: LLM-as-Judge](15-llm-as-judge-and-evaluation-infrastructure.md).\n\n## Personal Takeaways\nUse the **My Study Notes** drawer to capture timestamped lessons directly in your browser."},
    16:{"id":"lectures/16-guest-lecture-swe-bench","lectureNum":16,"title":"Lecture 16: Guest Lecture — SWE-bench","shortTitle":"Guest Lecture: SWE-bench","stage":"stage-4","isMain":True,"isVideoOnly":True,"summary":"Video-only guest lecture by Carlos Jimenez and Alexander Wettig (creators of SWE-bench) on real-world GitHub issue resolution benchmarks and coding agent evaluations.","officialUrl":OFFICIAL_URL,"body":"# Lecture 16: Guest Lecture — SWE-bench\n\n> **Video-only session.** On the official Stanford CS 329Z schedule, this session by Carlos Jimenez and Alexander Wettig (Anthropic) has no published slide deck.\n\n## How SWE-bench Fits the 4-Tuple Framework\n1. **Request:** A real GitHub issue description from an open-source repository.\n2. **Environment:** A pinned Docker container checked out at the base commit.\n3. **Stopping criteria:** Agent produces a unified `git diff` patch (or hits step/token budget).\n4. **Scorer:** Hidden unit tests (`FAIL_TO_PASS` and `PASS_TO_PASS`) run inside the container.\n\n## Connected Reading in This Wiki\n- [Lecture 13: Evaluation Fundamentals & Benchmark Design](13-evaluation-fundamentals-and-benchmark-design.md)\n- [Lecture 15: LLM-as-Judge & Evaluation Infrastructure](15-llm-as-judge-and-evaluation-infrastructure.md)\n- [Lecture 18: Coding & Software Agents](18-coding-and-software-agents.md)\n- [Execution-based evaluation of code](../concepts/execution-based-evaluation-of-code.md)\n"},
}

PAPER_VIDEO_THEMES = [
    "Foundations of Agents",
    "Memory and Context Engineering",
    "Agent Evaluation",
    "Post-training and Agent Optimization",
    "Proactive & Human-Facing Agents",
    "Multi-Agent Systems",
    "Computer-Use & Web Agents",
]

FALLBACK_PAPER_VIDEOS = [
    {"title":"Context Language Models","presenter":"Minxuan Cao","videoUrl":"https://youtu.be/jtp9G5dfpXw","theme":"Memory and Context Engineering"},
    {"title":"Defeating Prompt Injections by Design","presenter":"Simon Casper","videoUrl":"https://youtu.be/Soe4YVhD6kg","theme":"Foundations of Agents"},
    {"title":"SparkMe: Adaptive Semi-Structured Interviewing for Qualitative Insight Discovery","presenter":"Lea Chen","videoUrl":"https://www.youtube.com/watch?v=at8wk7XTt4c","theme":"Proactive & Human-Facing Agents"},
    {"title":"Sherpa: Teaching LLMs to Teach Adaptively","presenter":"Francois Chesnay","videoUrl":"https://youtu.be/jUMnju5R5Pc","theme":"Proactive & Human-Facing Agents"},
    {"title":"GEPA: Reflective Prompt Evolution Can Outperform Reinforcement Learning","presenter":"Velissarios Christodoulou","videoUrl":"https://youtu.be/Zywt2oOPobk","theme":"Post-training and Agent Optimization"},
    {"title":"Harness²: Recursive Agent Harnessing for an Open World","presenter":"Srijit Ghosh","videoUrl":"https://www.youtube.com/watch?v=Xu4zoIHA1SA","theme":"Foundations of Agents"},
    {"title":"From Recall to Forgetting: Benchmarking Long-Term Memory for Personalized Agents","presenter":"Sam Goncalves","videoUrl":"https://youtu.be/REns_mmifZE","theme":"Memory and Context Engineering"},
    {"title":"MemAgent: Reshaping Long-Context LLM with Multi-Conv RL-based Memory Agent","presenter":"Rydham Goyal","videoUrl":"https://drive.google.com/file/d/1ZkMwXkPBaDE0b5WbKzJFmaTEFIWVuTgL/view","theme":"Memory and Context Engineering"},
    {"title":"One-Sided Verification Under Limited Expert Review","presenter":"Xinrui Jiang","videoUrl":"https://youtu.be/ldKoEnAebRM","theme":"Agent Evaluation"},
    {"title":"Defeating Prompt Injections by Design","presenter":"Isaac Kan","videoUrl":"https://youtu.be/vjWIz2SQa8M","theme":"Foundations of Agents"},
    {"title":"AgentClinic: A Multimodal Agent Benchmark to Evaluate AI in Simulated Clinical Environments","presenter":"Matthew Kim","videoUrl":"https://youtu.be/wMKP5E1oKS8","theme":"Agent Evaluation"},
    {"title":"Gödel Agent: A Self-Referential Agent Framework for Recursively Self-Improvement","presenter":"Mohammad Shoaib Lari","videoUrl":"https://www.youtube.com/watch?v=iBd7sPjKrcU","theme":"Post-training and Agent Optimization"},
    {"title":"INTIMA: A Benchmark for Human-AI Companionship Behavior","presenter":"Daisy Wang","videoUrl":"https://www.youtube.com/watch?v=vRx2fj9CGTY","theme":"Proactive & Human-Facing Agents"},
    {"title":"FlashProve: An Open-Source Library for Provable Inference","presenter":"Chenchen Zhao","videoUrl":"https://www.youtube.com/watch?v=NYI264lSiRU","theme":"Agent Evaluation"},
]

IMG_EXTENSIONS = {".svg", ".png", ".jpg", ".jpeg", ".gif", ".webp"}
REF_DEF_RE = re.compile(r"^\s*\[([^\]]+)\]:\s*<?([^>\s]+)>?(?:\s+[\"'(\[][^\"')\]]*[\"')\]])?\s*$")

def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8", errors="replace")

def safe_doc_slug(node_id: str) -> str:
    return re.sub(r"[^a-zA-Z0-9_-]", "__", node_id)

def resolve_md_refs(text: str) -> str:
    """Resolve Markdown reference-style links ([label][ref], [label][], [ref]) and strip definitions."""
    refs = {}
    kept_lines = []
    in_code = False
    for line in text.splitlines():
        if line.strip().startswith("```"):
            in_code = not in_code
            kept_lines.append(line)
            continue
        if not in_code:
            m = REF_DEF_RE.match(line)
            if m:
                refs[m.group(1).strip().lower()] = m.group(2).strip()
                continue
        kept_lines.append(line)
    if not refs:
        return text

    out_lines = []
    in_code = False
    for line in kept_lines:
        if line.strip().startswith("```"):
            in_code = not in_code
            out_lines.append(line)
            continue
        if in_code:
            out_lines.append(line)
            continue
        # [label][ref] and [label][]
        def repl_full(m):
            bang, label, ref = m.group(1), m.group(2), (m.group(3) or m.group(2)).strip().lower()
            if ref in refs:
                return f"{bang}[{label}]({refs[ref]})"
            return m.group(0)
        line = re.sub(r"(!?)\[([^\]]+)\]\[([^\]]*)\]", repl_full, line)
        out_lines.append(line)
    return "\n".join(out_lines)

def strip_md_inline(s: str) -> str:
    s = re.sub(r"!\[([^\]]*)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", s)
    s = re.sub(r"\[([^\]]+)\]\[[^\]]*\]", r"\1", s)
    s = re.sub(r"[`*_~]", "", s)
    return re.sub(r"\s+", " ", s).strip()

def slugify(text: str, used: dict) -> str:
    base = re.sub(r"\s+", "-", re.sub(r"[^a-z0-9\s-]", "", strip_md_inline(text).lower())).strip("-") or "section"
    if base not in used:
        used[base] = 1
        return base
    idx = used[base]
    used[base] += 1
    return f"{base}-{idx}"

def estimate_reading_min(text: str) -> int:
    return max(1, round(len(re.findall(r"\b\w+\b", text)) / 220))

def extract_title(text: str, fallback: str) -> str:
    for line in text.splitlines():
        m = re.match(r"^#\s+(.+)$", line.strip())
        if m: return strip_md_inline(m.group(1))
    return fallback

BOILERPLATE_PREFIXES = (
    "course material:", "**course material:**",
    "reading time:", "**reading time:**",
    "helpful first:", "**helpful first:**",
    "prerequisites:", "**prerequisites:**",
    "shorter concept guides:", "companion guide",
    "<details", "</details", "<summary", "</summary",
    "> **note", "> note:",
)

def extract_summary(text: str) -> str:
    started, paras, in_details = False, [], False
    for line in text.splitlines():
        st = line.strip()
        if not started:
            if st.startswith("# "): started = True
            continue
        low = st.lower()
        if low.startswith("<details"):
            in_details = True; continue
        if low.startswith("</details"):
            in_details = False; continue
        if in_details:
            continue
        if not st:
            if paras: break
            continue
        if st.startswith(("#","![","[![","```","|","---")) or any(low.startswith(bp) for bp in BOILERPLATE_PREFIXES):
            if paras: break
            continue
        if st.startswith(">"):
            st = st.lstrip("> ").strip()
            if not st or any(st.lower().startswith(bp) for bp in BOILERPLATE_PREFIXES): continue
        if st.startswith(("- ","* ")) or re.match(r"^\d+\.\s+", st):
            if paras: break
            continue
        if st.count(" | ") >= 2:
            continue
        paras.append(st)
        if len(" ".join(paras)) > 260: break
    summary = strip_md_inline(" ".join(paras))
    return summary[:237].rsplit(" ",1)[0] + "..." if len(summary) > 240 else summary

def extract_headings(text: str):
    headings, used, in_code = [], {}, False
    for line in text.splitlines():
        if line.strip().startswith("```"): in_code = not in_code; continue
        if in_code: continue
        m = re.match(r"^(#{2,3})\s+(.+)$", line)
        if m:
            headings.append({"level":len(m.group(1)),"text":strip_md_inline(m.group(2)),"slug":slugify(m.group(2),used)})
    return headings

def extract_youtube_id(url: str) -> str:
    m = re.search(r"(?:youtube\.com/watch\?v=|youtu\.be/|youtube-nocookie\.com/embed/)([A-Za-z0-9_-]{11})", url or "")
    return m.group(1) if m else ""

def classify_paper_theme(title: str) -> str:
    t = title.lower()
    if any(k in t for k in ("memory","context","forgetting","memagent","long-context")): return "Memory and Context Engineering"
    if any(k in t for k in ("benchmark","verification","provable","eval","clinic")): return "Agent Evaluation"
    if any(k in t for k in ("gepa","evolution","reinforcement","gödel","godel","self-improvement","post-training","rl")): return "Post-training and Agent Optimization"
    if any(k in t for k in ("interview","teach","companion","intima","proactive","human-ai")): return "Proactive & Human-Facing Agents"
    if any(k in t for k in ("multi-agent","swarm","team")): return "Multi-Agent Systems"
    if any(k in t for k in ("computer-use","web agent","browser")): return "Computer-Use & Web Agents"
    return "Foundations of Agents"

def try_fetch_official_schedule():
    found = {}
    try:
        page = urllib.request.urlopen(urllib.request.Request(OFFICIAL_URL, headers={"User-Agent":UA}), timeout=6).read().decode("utf-8", errors="replace")
        lnum = 0
        for r in re.findall(r"<tr[^>]*>(.*?)</tr>", page, re.S|re.I):
            if 'class="lec-title"' not in r: continue
            tm = re.search(r'<span class="lec-title">(.*?)</span>', r, re.S)
            title = htmllib.unescape(re.sub(r"<[^>]+>","",tm.group(1))).strip() if tm else ""
            if "No Class" in title or "Final Project Demo Day" in title: continue
            lnum += 1
            sl = re.search(r'href="([^"]*slides/lecture\d+\.pdf)"', r, re.I)
            vi = re.search(r'class="video-link"\s+href="([^"]+)"', r, re.I) or re.search(r'href="(https?://(?:www\.)?(?:youtube\.com/watch\?v=[A-Za-z0-9_-]{11}|youtu\.be/[A-Za-z0-9_-]{11}))"', r, re.I)
            co = re.search(r'href="(https?://github\.com/cs329z/[^"]+)"', r, re.I)
            e = {}
            if sl: e["slidesUrl"] = sl.group(1)
            if vi: e["videoUrl"] = vi.group(1)
            if co: e["codeUrl"] = co.group(1)
            found[lnum] = e
    except Exception:
        pass
    return found

def try_fetch_paper_videos():
    videos, mode = [], "live"
    try:
        page = urllib.request.urlopen(urllib.request.Request(PAPER_VIDEOS_URL, headers={"User-Agent":UA}), timeout=6).read().decode("utf-8", errors="replace")
        for m in re.finditer(r'<a class="video-card-link"[^>]*href="([^"]+)"[^>]*data-embed="([^"]*)"[^>]*data-title="([^"]*)"[^>]*data-presenter="([^"]*)"', page, re.S):
            href, embed, title, pres = [htmllib.unescape(m.group(i)).strip() for i in (1,2,3,4)]
            yt = extract_youtube_id(href) or extract_youtube_id(embed)
            videos.append({"id":"pv-"+re.sub(r"[^a-z0-9]+","-",(title+"-"+pres).lower()).strip("-")[:64],"title":title,"presenter":pres,"theme":classify_paper_theme(title),"videoUrl":href,"embedUrl":embed or (f"https://www.youtube-nocookie.com/embed/{yt}?autoplay=1&rel=0" if yt else ""),"thumbUrl":f"https://i.ytimg.com/vi/{yt}/hqdefault.jpg" if yt else "","isYoutube":bool(yt)})
    except Exception:
        pass
    if not videos:
        mode = "fallback"
        for it in FALLBACK_PAPER_VIDEOS:
            yt = extract_youtube_id(it["videoUrl"])
            videos.append({"id":"pv-"+re.sub(r"[^a-z0-9]+","-",(it["title"]+"-"+it["presenter"]).lower()).strip("-")[:64],"title":it["title"],"presenter":it["presenter"],"theme":it["theme"],"videoUrl":it["videoUrl"],"embedUrl":f"https://www.youtube-nocookie.com/embed/{yt}?autoplay=1&rel=0" if yt else "","thumbUrl":f"https://i.ytimg.com/vi/{yt}/hqdefault.jpg" if yt else "","isYoutube":bool(yt)})
    return {"sourceUrl":PAPER_VIDEOS_URL,"sourceMode":mode,"themes":PAPER_VIDEO_THEMES,"items":videos}

def extract_official_links(text, lnum, live_sched):
    sched, live = OFFICIAL_SCHEDULE.get(lnum, {}), live_sched.get(lnum, {})
    slides = live.get("slidesUrl") or sched.get("slidesUrl", "")
    ms = re.search(r"https?://web\.stanford\.edu/class/cs329z/slides/[^\s\)\]>\"']+\.pdf", text, re.I)
    if ms: slides = ms.group(0)
    video = live.get("videoUrl") or sched.get("videoUrl", "")
    if not video:
        mv = re.search(r"https?://(?:www\.)?(?:youtube\.com/watch\?v=([A-Za-z0-9_-]{11})|youtu\.be/([A-Za-z0-9_-]{11}))", text)
        if mv: video = f"https://youtu.be/{mv.group(1) or mv.group(2)}"
    code = live.get("codeUrl") or sched.get("codeUrl", "")
    if not code:
        mc = re.search(r"https?://(?:colab\.research\.google\.com|github\.com/(?!bohr109/cs329z-learning-notes)[^\s\)\]>\"']*(?:cs329z|stanford|dspy|langgraph))[^\s\)\]>\"']*", text, re.I)
        if mc: code = mc.group(0).rstrip(".,;)")
    return {"slidesUrl":slides,"videoUrl":video,"codeUrl":code,"lectureDate":sched.get("date",""),"week":sched.get("week"),"instructors":sched.get("instructors","Diyi Yang, Michael Ryan, John Yang"),"readings":sched.get("readings",[])}

def extract_images_with_context(text: str, rel_file: str):
    imgs, seen, base_dir, lines, heading, in_code = [], set(), Path(rel_file).parent, text.splitlines(), "", False
    clean_p = lambda pl: strip_md_inline(" ".join(x.strip() for x in pl if x.strip()))
    for i, line in enumerate(lines):
        st = line.strip()
        if st.startswith("```"): in_code = not in_code; continue
        if in_code: continue
        hm = re.match(r"^#{1,4}\s+(.+)$", st)
        if hm: heading = strip_md_inline(hm.group(1)); continue
        for m in re.finditer(r"!\[([^\]]*)\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)", st):
            alt, target = m.group(1).strip(), m.group(2).strip()
            if target.startswith(("http://","https://","data:")): continue
            res = Path(os.path.normpath(str(base_dir / target))).as_posix()
            if not res.startswith(("resources/","examples/")) or "social-preview" in res: continue
            src = "assets/" + res
            if src in seen: continue
            seen.add(src)
            pb, j = [], i - 1
            while j >= 0 and not lines[j].strip(): j -= 1
            while j >= 0 and lines[j].strip() and not lines[j].strip().startswith(("#","![","[![","```","|","---","<details","</details","<summary")): pb.insert(0, lines[j]); j -= 1
            nb, k = [], i + 1
            while k < len(lines) and not lines[k].strip(): k += 1
            while k < len(lines) and lines[k].strip() and not lines[k].strip().startswith(("#","![","[![","```","|","---","<details","</details","<summary")): nb.append(lines[k]); k += 1
            desc = " ".join(x for x in (clean_p(pb), clean_p(nb)) if x and len(x) > 25) or alt
            if len(desc) > 520: desc = desc[:517].rsplit(" ",1)[0] + "..."
            imgs.append({"alt":alt,"src":src,"raw":res,"sectionHeading":heading,"description":desc})
    return imgs

def extract_internal_links(text: str, rel_file: str):
    links, base_dir = [], Path(rel_file).parent
    for m in re.finditer(r"(?<!!)\[[^\]]+\]\(([^)#\s]+)(?:#[^)\s]*)?\)", text):
        t = m.group(1)
        if t.startswith(("http://","https://","mailto:","data:")) or not t.endswith(".md"): continue
        res = Path(os.path.normpath(str(base_dir / t))).as_posix()
        if res.endswith(".md") and res[:-3] not in links: links.append(res[:-3])
    return links

def stage_for_lecture(num: int) -> str:
    for s in STAGES:
        if num in s["lectures"]: return s["id"]
    return "stage-2"

def logical_diagram_group(rel: str) -> str:
    parts = rel.split("/")
    if parts[0] == "examples": return "Runnable Labs"
    if len(parts) == 2: return "Overview & Roadmaps"
    sub = parts[1].lower()
    if sub.startswith("lecture-"): return "Lectures"
    if "concept" in sub: return "Concepts"
    if "field-note" in sub: return "Field Notes & Debugging"
    return "Benchmarks & Cases"

def parse_glossary(text: str, nodes: dict):
    items, cur, buf = [], None, []
    for line in text.splitlines():
        m = re.match(r"^###\s+(.+)$", line.strip())
        if m:
            if cur and buf: items.append({"term":cur,"definition":" ".join(buf).strip()})
            cur, buf = strip_md_inline(m.group(1)), []
        elif cur:
            if line.startswith("## "):
                if buf: items.append({"term":cur,"definition":" ".join(buf).strip()})
                cur, buf = None, []
            elif line.strip(): buf.append(line.strip())
    if cur and buf: items.append({"term":cur,"definition":" ".join(buf).strip()})
    cache = {nid:(n["title"]+" "+n.get("_body","")[:12000]).lower() for nid,n in nodes.items()}
    used, prio = {}, {"lecture":0,"companion":1,"concept":2,"lab":3,"field-note":4}
    for it in items:
        it["slug"] = slugify(it["term"], used)
        key = re.sub(r"\s*\([^)]*\)\s*$","",it["term"]).strip().lower()
        matches = []
        if len(key) >= 3:
            pat = re.compile(r"\b"+re.escape(key)+r"\b")
            matches = [nid for nid,txt in cache.items() if pat.search(txt)]
        matches.sort(key=lambda x:(prio.get(nodes[x]["type"],9),nodes[x].get("lectureNum",99),nodes[x]["title"]))
        it["usedIn"], it["mentionCount"] = matches[:16], len(matches)
    return items

def parse_study_guide_tracks(text: str, nodes: dict):
    text = resolve_md_refs(text)
    time_map = {m.group(1).strip():m.group(2).strip() for line in text.splitlines() if (m:=re.match(r"^\|\s*[^|]+\|\s*\[[^\]]+\]\(#([^)]+)\)\s*\|\s*([^|]+)\|",line))}
    tracks, debugs, sec, cur = [], [], None, None
    for line in text.splitlines():
        if line.startswith("## Learn a topic in order"): sec = "tracks"; continue
        if line.startswith("## Answer a specific question"): sec = "debug"; continue
        if line.startswith("## Extended comparisons") or line.startswith("## Use a path with an assistant"): sec, cur = None, None; continue
        m = re.match(r"^###\s+(.+)$", line)
        if m and sec in ("tracks","debug"):
            title = strip_md_inline(m.group(1))
            slug = re.sub(r"[^a-z0-9]+","-",title.lower()).strip("-")
            cur = {"title":title,"slug":slug,"estTime":time_map.get(slug,""),"markdown":""}
            (tracks if sec=="tracks" else debugs).append(cur); continue
        if cur is not None: cur["markdown"] += line + "\n"
    for it in tracks + debugs:
        md = it["markdown"].strip()
        it["markdown"] = md
        it["links"] = [nid for nid in extract_internal_links(md,"STUDY_GUIDE.md") if nid in nodes]
        it["images"] = [im["src"] for im in extract_images_with_context(md,"STUDY_GUIDE.md")]
        intro, steps, closing, seen_st, cst = [], [], [], False, None
        for ln in md.splitlines():
            st = ln.strip()
            sm = re.match(r"^(\d+)\.\s+(.+)$", st)
            if sm:
                seen_st = True
                if cst: steps.append(cst)
                cst = {"num":int(sm.group(1)),"markdown":sm.group(2).strip()}; continue
            if not seen_st:
                if st and not st.startswith("!["): intro.append(st)
            else:
                if st.startswith(("**You should be able to:**","**Next:**","**Apply it:**")):
                    if cst: steps.append(cst); cst = None
                    closing.append(st)
                elif cst and st: cst["markdown"] += " " + st
                elif st and closing: closing[-1] += " " + st
                elif st: closing.append(st)
        if cst: steps.append(cst)
        for s in steps:
            s["text"] = strip_md_inline(s["markdown"])
            s["links"] = [nid for nid in extract_internal_links(s["markdown"],"STUDY_GUIDE.md") if nid in nodes]
            s["nodeIds"] = s["links"]
        it["intro"], it["closing"], it["steps"] = "\n\n".join(intro), "\n\n".join(closing), steps
        it["summary"] = strip_md_inline(intro[0]) if intro else extract_summary("# "+it["title"]+"\n\n"+md)
        rd = list(it["images"])
        for nid in it["links"]:
            for im in nodes[nid]["images"]:
                if im["src"] not in rd: rd.append(im["src"])
                if len(rd) >= 8: break
            if len(rd) >= 8: break
        it["relatedDiagrams"] = rd
    return tracks, debugs

def get_git_commit(repo: Path) -> str:
    try: return subprocess.check_output(["git","rev-parse","--short","HEAD"],cwd=str(repo),stderr=subprocess.DEVNULL,timeout=5).decode("utf-8").strip()
    except Exception: return "unknown"

def build_repo_data(repo: Path):
    nodes, existing = {}, set()
    live_sched, paper_videos = try_fetch_official_schedule(), try_fetch_paper_videos()
    for p in sorted((repo/"lectures").glob("*.md")):
        if p.name == "README.md": continue
        rel, raw_text = f"lectures/{p.name}", read_text(p)
        text = resolve_md_refs(raw_text)
        m = re.match(r"^(\d+)([a-z]?)-", p.name)
        lnum, suffix = (int(m.group(1)), m.group(2)) if m else (0, "")
        is_main = suffix == ""
        if is_main: existing.add(lnum)
        title, nid = extract_title(text, p.stem), rel[:-3]
        imgs = extract_images_with_context(text, rel)
        nodes[nid] = {"id":nid,"docSlug":safe_doc_slug(nid),"docFile":"data/docs/"+safe_doc_slug(nid)+".js","type":"lecture" if is_main else "companion","lectureNum":lnum,"suffix":suffix,"isMain":is_main,"isVideoOnly":False,"stage":stage_for_lecture(lnum),"title":title,"shortTitle":re.sub(r"^Lecture\s+\d+:\s*","",title),"summary":extract_summary(text),"headings":extract_headings(text),"readingMin":estimate_reading_min(text),"images":imgs,"imageCount":len(imgs),"links":extract_internal_links(text,rel),"relPath":rel,"githubUrl":f"{REPO_URL}/blob/main/{rel}",**(extract_official_links(text,lnum,live_sched) if is_main else {}),"_body":text}
    for lnum, v in VIDEO_ONLY_LECTURES.items():
        if lnum in existing: continue
        sc, lv, nid = OFFICIAL_SCHEDULE.get(lnum,{}), live_sched.get(lnum,{}), v["id"]
        nodes[nid] = {"id":nid,"docSlug":safe_doc_slug(nid),"docFile":"data/docs/"+safe_doc_slug(nid)+".js","type":"lecture","lectureNum":lnum,"suffix":"","isMain":True,"isVideoOnly":True,"stage":v["stage"],"title":v["title"],"shortTitle":v["shortTitle"],"summary":v["summary"],"headings":extract_headings(v["body"]),"readingMin":estimate_reading_min(v["body"]),"images":[],"imageCount":0,"links":extract_internal_links(v["body"],f"lectures/{lnum}.md"),"relPath":None,"githubUrl":v["officialUrl"],"slidesUrl":"","videoUrl":lv.get("videoUrl") or sc.get("videoUrl",""),"codeUrl":"","lectureDate":sc.get("date",""),"week":sc.get("week"),"instructors":sc.get("instructors",""),"readings":sc.get("readings",[]),"_body":v["body"]}
    for folder, ntype in (("concepts","concept"),("field-notes","field-note")):
        for p in sorted((repo/folder).glob("*.md")):
            if p.name == "README.md": continue
            rel, text = f"{folder}/{p.name}", resolve_md_refs(read_text(p))
            title, nid = extract_title(text, p.stem.replace("-"," ").title()), rel[:-3]
            imgs = extract_images_with_context(text, rel)
            nodes[nid] = {"id":nid,"docSlug":safe_doc_slug(nid),"docFile":"data/docs/"+safe_doc_slug(nid)+".js","type":ntype,"title":title,"shortTitle":title,"summary":extract_summary(text),"headings":extract_headings(text),"readingMin":estimate_reading_min(text),"images":imgs,"imageCount":len(imgs),"links":extract_internal_links(text,rel),"relPath":rel,"githubUrl":f"{REPO_URL}/blob/main/{rel}","_body":text}
    if (repo/"examples").exists():
        for d in sorted((repo/"examples").iterdir()):
            rm = d/"README.md"
            if d.is_dir() and rm.exists():
                rel, text = f"examples/{d.name}/README.md", resolve_md_refs(read_text(rm))
                nid, imgs = f"examples/{d.name}/README", extract_images_with_context(text, rel)
                nodes[nid] = {"id":nid,"docSlug":safe_doc_slug(nid),"docFile":"data/docs/"+safe_doc_slug(nid)+".js","type":"lab","title":extract_title(text,d.name),"shortTitle":d.name,"files":sorted([f.name for f in d.iterdir() if f.is_file()]),"zeroInstall":bool(re.search(r"no python packages|zero[- ]dependenc|without installing",text,re.I)),"summary":extract_summary(text),"headings":extract_headings(text),"readingMin":estimate_reading_min(text),"images":imgs,"imageCount":len(imgs),"links":extract_internal_links(text,rel),"relPath":rel,"githubUrl":f"{REPO_URL}/tree/main/examples/{d.name}","_body":text}
    backlinks, edges, seen = {k:[] for k in nodes}, [], set()
    for nid, n in nodes.items():
        valid = []
        for t in n["links"]:
            if t in nodes and t != nid:
                valid.append(t)
                if nid not in backlinks[t]: backlinks[t].append(nid)
                if (nid,t) not in seen: seen.add((nid,t)); edges.append({"source":nid,"target":t})
        n["links"] = valid
    for nid, bl in backlinks.items(): nodes[nid]["backlinks"] = bl
    for nid, n in nodes.items():
        if "stage" not in n:
            lnums = [nodes[r]["lectureNum"] for r in (n["links"]+n["backlinks"]) if r in nodes and nodes[r].get("lectureNum")]
            n["stage"] = stage_for_lecture(sorted(lnums)[0]) if lnums else ""
    tracks, debugs = parse_study_guide_tracks(read_text(repo/"STUDY_GUIDE.md"), nodes) if (repo/"STUDY_GUIDE.md").exists() else ([],[])
    glossary = parse_glossary(resolve_md_refs(read_text(repo/"GLOSSARY.md")), nodes) if (repo/"GLOSSARY.md").exists() else []
    gallery = []
    for root in [d for d in (repo/"resources", repo/"examples") if d.exists()]:
        for f in sorted(root.rglob("*")):
            if not f.is_file() or f.suffix.lower() not in IMG_EXTENSIONS: continue
            rel = f.relative_to(repo).as_posix()
            if "social-preview" in rel: continue
            parts = rel.split("/")
            cat, grp = (parts[1] if len(parts)>2 else "overview"), logical_diagram_group(rel)
            used_by, best = [], None
            for nid, n in nodes.items():
                for im in n["images"]:
                    if im["raw"] == rel:
                        used_by.append(nid)
                        if not best or len(im["description"]) > len(best["description"]): best = im
            rel_lecs = [x for x in used_by if nodes[x]["type"]=="lecture"]
            rel_cons = [x for x in used_by if nodes[x]["type"]=="concept"]
            rel_fns = [x for x in used_by if nodes[x]["type"]=="field-note"]
            dbg_ins = None
            if rel_fns: fn0 = nodes[rel_fns[0]]; dbg_ins = {"id":fn0["id"],"title":fn0["title"],"summary":fn0["summary"]}
            else:
                for lid in rel_lecs:
                    lf = [x for x in nodes[lid]["links"] if nodes[x]["type"]=="field-note"]
                    if lf: fn0 = nodes[lf[0]]; dbg_ins = {"id":fn0["id"],"title":fn0["title"],"summary":fn0["summary"]}; break
            m_st = re.search(r"lecture-(\d{2})", rel)
            stage = stage_for_lecture(int(m_st.group(1))) if m_st else (nodes[used_by[0]].get("stage","") if used_by else "")
            alt = best["alt"] if best else ""
            gallery.append({"src":"assets/"+rel,"raw":rel,"title":alt if (alt and len(alt)<=78) else f.stem.replace("-"," ").replace("_"," ").title(),"caption":alt,"sectionHeading":best["sectionHeading"] if best else "","description":(best["description"] if best else "") or alt or f"Diagram from {grp} ({cat}).","category":cat,"group":grp,"stage":stage,"ext":f.suffix.lower().lstrip("."),"usedBy":used_by,"relatedLectures":rel_lecs,"relatedConcepts":rel_cons,"relatedFieldNotes":rel_fns,"relatedDebugPaths":[d["slug"] for d in debugs if any(x in d["links"] for x in used_by)],"debugInsight":dbg_ins})
    counts = {"lecturesMain":sum(1 for n in nodes.values() if n["type"]=="lecture"),"companions":sum(1 for n in nodes.values() if n["type"]=="companion"),"concepts":sum(1 for n in nodes.values() if n["type"]=="concept"),"fieldNotes":sum(1 for n in nodes.values() if n["type"]=="field-note"),"labs":sum(1 for n in nodes.values() if n["type"]=="lab"),"diagrams":len(gallery),"edges":len(edges),"glossary":len(glossary),"tracks":len(tracks),"debugPaths":len(debugs),"paperVideos":len(paper_videos["items"]),"officialRepos":len(OFFICIAL_REPOS)}
    mn, docs = {}, {}
    for nid, n in nodes.items():
        docs[nid] = {"id":nid,"body":n.pop("_body")}
        nl = dict(n); nl["images"] = [{"src":im["src"],"raw":im["raw"],"alt":im["alt"][:140]} for im in n["images"]]
        mn[nid] = nl
    return {"meta":{"repo":"bohr109/cs329z-learning-notes","repoUrl":REPO_URL,"course":"Stanford CS 329Z: Engineering AI Agents (Fall 2026)","licenseDocs":"CC BY 4.0","licenseCode":"MIT","officialUrl":OFFICIAL_URL,"paperVideosUrl":PAPER_VIDEOS_URL,"officialOrgUrl":OFFICIAL_ORG_URL,"notebookLmUrl":NOTEBOOKLM_URL,"commit":get_git_commit(repo),"builtAt":datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ"),"hasCourseMap":(repo/"resources"/"cs329z-course-map.svg").exists(),"counts":counts},"stages":STAGES,"officialRepos":OFFICIAL_REPOS,"paperVideos":paper_videos,"nodes":mn,"edges":edges,"tracks":tracks,"debugPaths":debugs,"glossary":glossary,"gallery":gallery}, docs

def copy_assets(repo: Path, out: Path):
    ao = out/"assets"
    if ao.exists(): shutil.rmtree(ao)
    n = 0
    for folder in ("resources","examples"):
        root = repo/folder
        if not root.exists(): continue
        for f in root.rglob("*"):
            if f.is_file() and f.suffix.lower() in IMG_EXTENSIONS and "social-preview" not in f.relative_to(repo).as_posix():
                dst = ao/f.relative_to(repo); dst.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(f, dst); n += 1
    return n

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--repo", required=True); ap.add_argument("--out", required=True); ap.add_argument("--template", default="")
    args = ap.parse_args()
    repo, out = Path(args.repo).resolve(), Path(args.out).resolve()
    dd = out/"data"/"docs"
    if dd.exists(): shutil.rmtree(dd)
    dd.mkdir(parents=True, exist_ok=True)
    manifest, docs = build_repo_data(repo)
    copied = copy_assets(repo, out)
    mp = out/"data"/"manifest.js"
    mp.write_text("window.CS329Z_MANIFEST="+json.dumps(manifest,ensure_ascii=False,separators=(",",":"))+";\n", encoding="utf-8")
    for nid, p in docs.items():
        (dd/(safe_doc_slug(nid)+".js")).write_text(f"window.__CS329Z_DOC_CB({json.dumps(nid)},{json.dumps(p,ensure_ascii=False,separators=(',',':'))});\n", encoding="utf-8")
    for stale in ("wiki-data.js","manifest.json"):
        sp = out/"data"/stale
        if sp.exists(): sp.unlink()
    tpl = Path(args.template).resolve() if args.template else (Path(__file__).resolve().parent/"index.html")
    dst = out/"index.html"
    if tpl.exists() and tpl != dst: shutil.copy2(tpl, dst)
    print(f"OK manifest.js={round(mp.stat().st_size/1024,1)}KB docs={len(docs)} images={copied} paperVideos={manifest['meta']['counts']['paperVideos']}({manifest['paperVideos']['sourceMode']}) officialRepos={manifest['meta']['counts']['officialRepos']} commit={manifest['meta']['commit']}")

if __name__ == "__main__": main()
