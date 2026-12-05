r"""Session 8b showcase: a simple web page in front of your crew. Run it, don't type it.

Inside mywork\agent_preview, with your finished crew_api.py (step 4):

    uv run uvicorn showcase:app --port 8020

Then open  http://127.0.0.1:8020  in the browser.

The page sends the application to this file's /run endpoint, which starts YOUR crew
(build_crew from crew_api.py) and shows both agents' work: the loan officer's note
and the compliance checker's decision.
"""
import time

from fastapi import FastAPI, HTTPException
from fastapi.responses import HTMLResponse

from crew_api import Application, build_crew

app = FastAPI(title="Setu Bank Loan Review: showcase")


@app.post("/run")
async def run(application: Application):
    started = time.perf_counter()
    try:
        result = await build_crew().akickoff(inputs=application.model_dump())
    except Exception as error:
        raise HTTPException(status_code=502, detail=f"the crew could not finish the review: {type(error).__name__}")
    if result.pydantic is None:
        raise HTTPException(status_code=502, detail="the crew did not give a valid decision")
    return {
        "note": result.tasks_output[0].raw,
        "verdict": result.pydantic.verdict,
        "reason": result.pydantic.reason,
        "seconds": round(time.perf_counter() - started, 1),
        "llm_calls": len(result.tasks_output),
    }


PAGE = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Setu Bank · Loan review by two AI agents</title>
<style>
  :root { --ink:#14233c; --muted:#5b7a99; --line:#d8dfe8; --paper:#f6f8fb; --card:#ffffff; --teal:#0e8c8c; --green:#2e7d4f; --amber:#b45309; --red:#b91c1c; }
  * { box-sizing: border-box; }
  body { margin:0; font-family: "Segoe UI", system-ui, sans-serif; color:var(--ink); background:var(--paper); }
  header { background:var(--ink); color:#fff; padding:22px 32px; }
  header h1 { margin:0; font-size:24px; font-weight:600; }
  header p { margin:6px 0 0; color:#b9c7d8; font-size:15px; }
  main { max-width:1120px; margin:0 auto; padding:24px 24px 48px; display:grid; grid-template-columns: 340px 1fr; gap:24px; }
  .card { background:var(--card); border:1px solid var(--line); border-radius:12px; padding:20px; }
  h2 { font-size:16px; margin:0 0 14px; }
  label { display:block; font-size:13px; color:var(--muted); margin:12px 0 4px; }
  input { width:100%; padding:10px 12px; font-size:16px; border:1px solid var(--line); border-radius:8px; color:var(--ink); }
  input:focus { outline:2px solid var(--teal); border-color:var(--teal); }
  .presets { display:flex; gap:8px; margin-top:14px; flex-wrap:wrap; }
  .presets button { flex:1; background:#eef3f7; color:var(--ink); border:1px solid var(--line); border-radius:8px; padding:8px 10px; font-size:13px; cursor:pointer; }
  .go { width:100%; margin-top:18px; background:var(--teal); color:#fff; border:0; border-radius:8px; padding:13px; font-size:16px; font-weight:600; cursor:pointer; }
  .go:disabled { background:#9fb3c8; cursor:wait; }
  .ratio { margin-top:14px; font-size:14px; color:var(--muted); }
  .ratio b { color:var(--ink); font-size:18px; }
  .flow { display:grid; gap:16px; }
  .agent { border-left:5px solid var(--line); }
  .agent.done { border-left-color:var(--teal); }
  .agent .who { display:flex; align-items:center; gap:10px; margin-bottom:8px; }
  .dot { width:34px; height:34px; border-radius:50%; background:#eef3f7; color:var(--muted); display:grid; place-items:center; font-weight:700; }
  .agent.done .dot { background:var(--teal); color:#fff; }
  .who span.t { font-weight:600; font-size:16px; }
  .who span.s { font-size:13px; color:var(--muted); }
  .out { font-size:16px; line-height:1.55; min-height:26px; white-space:pre-wrap; }
  .out.wait { color:var(--muted); font-style:italic; }
  .badge { display:inline-block; padding:6px 16px; border-radius:999px; font-weight:700; font-size:18px; letter-spacing:.5px; margin-bottom:8px; }
  .APPROVE { background:#e6f4ea; color:var(--green); }
  .REFER { background:#fef3c7; color:var(--amber); }
  .meta { font-size:13px; color:var(--muted); margin-top:4px; }
  .err { color:var(--red); font-weight:600; }
  @media (max-width: 860px) { main { grid-template-columns: 1fr; } }
</style>
</head>
<body>
<header>
  <h1>Setu Bank · Loan review</h1>
  <p>Two AI agents review a personal loan application: one writes a note, one checks it against the 40% rule.</p>
</header>
<main>
  <section class="card">
    <h2>The application</h2>
    <label for="name">Applicant name</label><input id="name" value="Ravi">
    <label for="income">Monthly income (Rs)</label><input id="income" type="number" value="60000">
    <label for="loan">Loan amount (Rs)</label><input id="loan" type="number" value="500000">
    <label for="emi">Monthly EMI (Rs)</label><input id="emi" type="number" value="27000">
    <div class="ratio">EMI as a share of income: <b id="ratio">45%</b></div>
    <div class="presets">
      <button type="button" onclick="preset('Ravi',60000,500000,27000)">Ravi · 45%</button>
      <button type="button" onclick="preset('Meera',90000,600000,30000)">Meera · 33%</button>
      <button type="button" onclick="preset('Arjun',50000,400000,20000)">Arjun · 40%</button>
    </div>
    <button class="go" id="go" onclick="review()">Review this application</button>
  </section>
  <section class="flow">
    <div class="card agent" id="a1">
      <div class="who"><div class="dot">1</div><div><span class="t">Loan officer</span><br><span class="s">Agent 1 · writes a note · one LLM call</span></div></div>
      <div class="out wait" id="note">Waiting for an application.</div>
    </div>
    <div class="card agent" id="a2">
      <div class="who"><div class="dot">2</div><div><span class="t">Compliance checker</span><br><span class="s">Agent 2 · reads the note, applies the 40% rule · one LLM call</span></div></div>
      <div id="verdict"></div>
      <div class="out wait" id="reason">Waiting for the loan officer's note.</div>
    </div>
    <div class="meta" id="meta"></div>
  </section>
</main>
<script>
  const el = (id) => document.getElementById(id);
  function ratio() {
    const income = Number(el('income').value), emi = Number(el('emi').value);
    el('ratio').textContent = income > 0 ? Math.round(emi / income * 100) + '%' : 'n/a';
  }
  ['income', 'emi'].forEach((id) => el(id).addEventListener('input', ratio));
  function preset(name, income, loan, emi) {
    el('name').value = name; el('income').value = income; el('loan').value = loan; el('emi').value = emi; ratio();
  }
  function reset(first, second) {
    ['a1', 'a2'].forEach((id) => el(id).classList.remove('done'));
    el('note').className = 'out wait'; el('note').textContent = first;
    el('reason').className = 'out wait'; el('reason').textContent = second;
    el('verdict').innerHTML = ''; el('meta').textContent = '';
  }
  async function review() {
    const body = { name: el('name').value, monthly_income: Number(el('income').value), loan_amount: Number(el('loan').value), monthly_emi: Number(el('emi').value) };
    el('go').disabled = true; el('go').textContent = 'The agents are working ...';
    reset('The loan officer is writing the note ...', 'The compliance checker will read it next ...');
    try {
      const response = await fetch('/run', { method: 'POST', headers: { 'Content-Type': 'application/json' }, body: JSON.stringify(body) });
      const data = await response.json();
      if (!response.ok) {
        const why = Array.isArray(data.detail) ? data.detail.map((d) => d.loc[d.loc.length - 1] + ': ' + d.msg).join('; ') : data.detail;
        reset('', ''); el('note').className = 'out err';
        el('note').textContent = (response.status === 422 ? 'Refused at the door (status 422). ' : 'The review failed (status ' + response.status + '). ') + why;
        el('reason').textContent = response.status === 422 ? 'No agent was started: the application did not pass the check at the door.' : '';
      } else {
        el('a1').classList.add('done'); el('note').className = 'out'; el('note').textContent = data.note;
        el('a2').classList.add('done'); el('reason').className = 'out'; el('reason').textContent = data.reason;
        el('verdict').innerHTML = '<span class="badge ' + data.verdict + '">' + data.verdict + '</span>';
        el('meta').textContent = data.llm_calls + ' LLM calls · ' + data.seconds + ' seconds';
      }
    } catch (error) {
      reset('', ''); el('note').className = 'out err'; el('note').textContent = 'Could not reach the server. Is it still running?';
    }
    el('go').disabled = false; el('go').textContent = 'Review this application';
  }
</script>
</body>
</html>"""


@app.get("/", response_class=HTMLResponse)
def page():
    return PAGE
