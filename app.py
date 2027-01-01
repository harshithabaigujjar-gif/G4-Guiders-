from flask import Flask, request, jsonify, render_template_string
from datetime import date, timedelta

app = Flask(__name__)

HTML = r"""
<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>G4 GUIDERS</title>
<style>
*{box-sizing:border-box}
body{margin:0;font-family:Arial,sans-serif;background:linear-gradient(135deg,#fff0f6,#f1eaff);color:#34243d}
header{text-align:center;padding:25px 14px 18px;background:#fff9fd}
header h1{margin:0;color:#a34c91;font-size:30px;letter-spacing:1px}
header p{margin:8px 0 0;color:#765b7d}
nav{display:flex;gap:8px;justify-content:center;flex-wrap:wrap;padding:12px}
nav button,.choice,.send,.action{border:0;border-radius:22px;padding:11px 16px;background:#e8d7ff;color:#55376d;font-weight:bold;cursor:pointer}
nav button.active,.send{background:#b875bd;color:white}
main{max-width:850px;margin:12px auto;padding:0 13px 30px}
.panel{background:#fff;border-radius:20px;padding:19px;margin:12px 0;box-shadow:0 5px 18px #6d4b7715}
h2{color:#98549d;margin-top:0}
h3{color:#81518f}
input,select,textarea{width:100%;padding:12px;border:1px solid #e4cfe9;border-radius:12px;margin:6px 0 12px;font-size:16px}
button{font-size:14px}
button:focus,input:focus,textarea:focus{outline:2px solid #d5a4df}
.row{display:flex;gap:8px;flex-wrap:wrap}
.row>*{flex:1;min-width:130px}
.chat{height:310px;overflow-y:auto;background:#fff9fd;border-radius:15px;padding:12px;margin:10px 0}
.msg{padding:10px 13px;border-radius:15px;margin:8px 0;max-width:90%;white-space:pre-wrap;line-height:1.45}
.bot{background:#f0e4ff;margin-right:auto}
.user{background:#fce1ef;margin-left:auto}
.small{font-size:13px;color:#765f7c;line-height:1.5}
.event{border:1px solid #ecdaf0;border-radius:14px;padding:12px;margin:10px 0}
.task{display:flex;align-items:flex-start;gap:9px;padding:9px 0;border-bottom:1px solid #f1e8f3}
.task input{width:auto;margin:3px 0}
.hidden{display:none}
footer{text-align:center;color:#8b7790;font-size:12px;padding:10px}
a{color:#8b4d9c}
</style>
</head>
<body>
<header>
<h1>🌸 G4 GUIDERS</h1>
<p>Your Future, Our Guidance!</p>
</header>
<nav>
<button class="active" onclick="showTab('career',this)">Career Guide</button>
<button onclick="showTab('hack',this)">Hackathon Hub</button>
<button onclick="showTab('calendar',this)">My Calendar</button>
</nav>
<main>
<section id="career">
<div class="panel" id="welcome">
<h2>Welcome! ✨</h2>
<label>What should we call you?</label>
<input id="nameInput" placeholder="Enter your name">
<button class="send" onclick="saveName()">Start</button>
<p class="small">Your name and saved plans stay in this browser on this device.</p>
</div>
<div class="panel">
<h2 id="hello">Career Guidance Chat 💬</h2>
<p class="small">Choose a career area or type your question below.</p>
<div class="row" id="choices">
<button class="choice" onclick="choosePath('Engineering')">Engineering</button>
<button class="choice" onclick="choosePath('Medical')">Medical</button>
<button class="choice" onclick="choosePath('UPSC')">UPSC</button>
<button class="choice" onclick="choosePath('Commerce')">Commerce</button>
<button class="choice" onclick="choosePath('Law')">Law</button>
<button class="choice" onclick="choosePath('Arts and Design')">Arts & Design</button>
<button class="choice" onclick="choosePath('Other')">Other</button>
</div>
<div class="chat" id="chat"><div class="msg bot">Hi! Tell me what career you are interested in. I can suggest skills, books and a simple study routine.</div></div>
<div class="row">
<input id="message" placeholder="Ask about careers, skills, books, timetable..." onkeydown="if(event.key==='Enter')sendMessage()">
<button class="send" onclick="sendMessage()">Send</button>
</div>
</div>
</section>

<section id="hack" class="hidden">
<div class="panel">
<h2>🚀 Hackathon Hub</h2>
<p>Explore event platforms and always confirm dates, eligibility and rules on the official event page.</p>
<div class="event"><b>Unstop</b><p class="small">Student competitions and hackathons.</p><a href="https://unstop.com/" target="_blank" rel="noopener">Open Unstop</a></div>
<div class="event"><b>Devpost</b><p class="small">Online hackathon listings and project showcases.</p><a href="https://devpost.com/hackathons" target="_blank" rel="noopener">Open Devpost</a></div>
<div class="event"><b>MLH</b><p class="small">Student hackathon community and events.</p><a href="https://mlh.io/" target="_blank" rel="noopener">Open MLH</a></div>
<div class="event"><b>Smart India Hackathon</b><p class="small">Official information and announcements.</p><a href="https://www.sih.gov.in/" target="_blank" rel="noopener">Open SIH</a></div>
</div>
<div class="panel">
<h2>Save an event</h2>
<label>Hackathon name</label><input id="eventName" placeholder="Event name">
<div class="row"><div><label>Event date</label><input id="eventDate" type="date"></div><div><label>Registration deadline</label><input id="deadline" type="date"></div></div>
<label>Official event link (optional)</label><input id="eventLink" placeholder="https://...">
<button class="send" onclick="saveEvent()">Save event & create plan</button>
<p id="eventStatus" class="small"></p>
</div>
</section>

<section id="calendar" class="hidden">
<div class="panel">
<h2>🗓️ My Preparation Calendar</h2>
<div id="calendarContent" class="small">Save a hackathon in Hackathon Hub to create your preparation plan.</div>
</div>
</section>
</main>
<footer>G4 GUIDERS • Learn step by step 🌷</footer>
<script>
let userName=localStorage.getItem('g4_name')||'';
let careerPath=localStorage.getItem('g4_path')||'';
function showTab(id,btn){
 document.querySelectorAll('main section').forEach(s=>s.classList.add('hidden'));
 document.getElementById(id).classList.remove('hidden');
 document.querySelectorAll('nav button').forEach(b=>b.classList.remove('active'));
 btn.classList.add('active');
 if(id==='calendar')renderCalendar();
}
function saveName(){
 const n=document.getElementById('nameInput').value.trim();
 if(!n){alert('Please enter your name.');return}
 userName=n;localStorage.setItem('g4_name',n);
 document.getElementById('welcome').classList.add('hidden');
 document.getElementById('hello').textContent='Hello, '+n+'! 🌸 Career Guidance Chat';
 addMsg('bot','Welcome, '+n+'! Which career would you like to explore?');
}
function addMsg(who,text){
 const d=document.createElement('div');d.className='msg '+who;d.textContent=text;
 const c=document.getElementById('chat');c.appendChild(d);c.scrollTop=c.scrollHeight;
}
function choosePath(path){
 careerPath=path;localStorage.setItem('g4_path',path);
 document.getElementById('message').value='Guide me about '+path;
 sendMessage();
}
async function sendMessage(){
 const input=document.getElementById('message'),msg=input.value.trim();
 if(!msg)return;
 addMsg('user',msg);input.value='';
 try{
  const r=await fetch('/chat',{method:'POST',headers:{'Content-Type':'application/json'},
   body:JSON.stringify({message:msg,name:userName,path:careerPath})});
  if(!r.ok)throw new Error('Server response error');
  const data=await r.json();addMsg('bot',data.reply||'Please try asking in a different way.');
 }catch(e){addMsg('bot','I could not connect to the guidance service. Please check that the website server is running and try again.');}
}
function saveEvent(){
 const event={name:document.getElementById('eventName').value.trim(),
 date:document.getElementById('eventDate').value,
 deadline:document.getElementById('deadline').value,
 link:document.getElementById('eventLink').value.trim()};
 if(!event.name){alert('Please enter the hackathon name.');return}
 localStorage.setItem('g4_event',JSON.stringify(event));
 const tasks=['Read the official rules and eligibility details','Understand the problem statement and choose an idea',
 'Learn or revise the tools needed for your idea','Make a simple project plan and divide the work',
 'Build a basic working version of your project','Test it and improve the weak areas',
 'Prepare your presentation and practise explaining the project'];
 localStorage.setItem('g4_tasks',JSON.stringify(tasks.map(t=>({text:t,done:false}))));
 document.getElementById('eventStatus').textContent='Event saved! Your 7-step preparation plan is ready in My Calendar.';
}
function renderCalendar(){
 const box=document.getElementById('calendarContent'),ev=JSON.parse(localStorage.getItem('g4_event')||'null');
 if(!ev){box.textContent='Save a hackathon in Hackathon Hub to create your preparation plan.';return}
 let tasks=JSON.parse(localStorage.getItem('g4_tasks')||'[]');
 box.innerHTML='';
 const heading=document.createElement('h3');heading.textContent=ev.name;box.appendChild(heading);
 const dates=document.createElement('p');dates.textContent='Event date: '+(ev.date||'Not added')+' | Registration deadline: '+(ev.deadline||'Not added');box.appendChild(dates);
 if(ev.link){const a=document.createElement('a');a.href=ev.link;a.target='_blank';a.rel='noopener';a.textContent='Open saved official event link';box.appendChild(a)}
 tasks.forEach((t,i)=>{
  const label=document.createElement('label');label.className='task';
  const cb=document.createElement('input');cb.type='checkbox';cb.checked=t.done;
  cb.onchange=()=>{tasks[i].done=cb.checked;localStorage.setItem('g4_tasks',JSON.stringify(tasks));renderCalendar()};
  const span=document.createElement('span');span.textContent='Step '+(i+1)+': '+t.text;
  if(t.done)span.style.textDecoration='line-through';
  label.appendChild(cb);label.appendChild(span);box.appendChild(label);
 });
 const progress=document.createElement('p');progress.textContent=tasks.filter(t=>t.done).length+' of '+tasks.length+' tasks completed.';box.appendChild(progress);
 const clear=document.createElement('button');clear.className='action';clear.textContent='Clear saved event';clear.onclick=()=>{localStorage.removeItem('g4_event');localStorage.removeItem('g4_tasks');renderCalendar()};box.appendChild(clear);
}
if(userName){document.getElementById('welcome').classList.add('hidden');document.getElementById('hello').textContent='Welcome back, '+userName+'! 🌸 Career Guidance Chat'}
</script>
</body>
</html>
"""

CAREERS = {
    "engineering": {
        "about": "Engineering involves using maths, science and technology to solve real problems.",
        "skills": "Build problem-solving, programming, communication and teamwork skills. Start with Python or C, practise basic maths, and make small projects.",
        "books": "Beginner options: Python Crash Course by Eric Matthes (Python), Let Us C by Yashavant Kanetkar (C), and your college mathematics textbook. Choose books that match your current level.",
        "plan": "Simple weekly routine: 4 days for college topics, 2 days for coding practice and 1 day for revision. Study in short focused sessions and keep time for rest."
    },
    "medical": {
        "about": "Healthcare careers focus on understanding the human body, preventing illness and caring for people. Doctor is one path; allied health and research are other paths.",
        "skills": "Develop biology and chemistry foundations, careful observation, communication and empathy. Check the official eligibility and entrance requirements for each course.",
        "books": "Use your prescribed school or college biology and chemistry textbooks first. For entrance preparation, use the current syllabus-aligned books recommended by teachers.",
        "plan": "Make a weekly plan with regular biology and chemistry revision, practice questions, and one review session. Keep the plan realistic."
    },
    "upsc": {
        "about": "UPSC Civil Services is a competitive examination process for several public-service roles. It needs long-term learning, consistency and awareness of society.",
        "skills": "Build reading habits, clear writing, analytical thinking and understanding of history, geography, polity, economy and current affairs.",
        "books": "Start with NCERT textbooks for school-level history, geography, polity and economics. Later, use the official UPSC syllabus and previous question papers to guide your study.",
        "plan": "For now, build a gentle foundation: read reliable news, study one basic subject at a time, revise weekly and practise short summaries. Do not rush into an intense schedule."
    },
    "commerce": {
        "about": "Commerce explores business, accounting, finance, economics and how organisations work.",
        "skills": "Practise basic accounting, spreadsheets, communication, numerical reasoning and business awareness.",
        "books": "Start with your prescribed accountancy, business studies and economics textbooks. Add beginner Excel or spreadsheet lessons for practical skills.",
        "plan": "Study one core subject each day, practise problems regularly, review definitions and examples weekly, and keep a small business-news notebook."
    },
    "law": {
        "about": "Law focuses on rules, rights, duties and resolving disputes fairly. Careers include advocacy, legal research and public service.",
        "skills": "Develop reading comprehension, logical reasoning, clear writing, speaking and careful research.",
        "books": "Begin with introductory civics or political science textbooks and reliable explanations of the Constitution. Follow the syllabus for the law course or entrance test you are considering.",
        "plan": "Read a short passage daily, practise reasoning questions, learn one legal or constitutional concept at a time and revise weekly."
    },
    "arts": {
        "about": "Arts and design include visual communication, illustration, animation, product design, writing and many creative fields.",
        "skills": "Practise creativity, observation, visual communication, storytelling and using suitable design tools.",
        "books": "Start with beginner drawing or design-foundation books from your library and study design principles such as colour, shape, balance and typography.",
        "plan": "Create one small piece each week, keep a portfolio, study examples and spend time practising the skill you want to improve."
    }
}

def find_career(text, chosen):
    t = (text + " " + (chosen or "")).lower()
    if any(k in t for k in ["upsc", "ias", "civil service"]): return "upsc"
    if any(k in t for k in ["doctor", "medical", "medicine", "mbbs", "nurse"]): return "medical"
    if any(k in t for k in ["commerce", "account", "finance", "business"]): return "commerce"
    if any(k in t for k in ["law", "lawyer", "legal"]): return "law"
    if any(k in t for k in ["design", "artist", "arts", "animation", "creative"]): return "arts"
    if any(k in t for k in ["engineer", "engineering", "computer", "coding", "programming", "cse"]): return "engineering"
    return None

@app.route("/")
def home():
    return render_template_string(HTML)

@app.route("/chat", methods=["POST"])
def chat():
    data = request.get_json(silent=True) or {}
    message = str(data.get("message", "")).strip()
    name = str(data.get("name", "")).strip()
    chosen = str(data.get("path", "")).strip()
    if not message:
        return jsonify(reply="Please type a question first.")
    t = message.lower()
    career = find_career(message, chosen)
    greeting = (name + ", ") if name else ""

    if any(k in t for k in ["hello", "hi", "hey"]):
        reply = f"Hello {name or 'there'}! 🌸 What career would you like to explore? You can ask about skills, books or a study timetable."
    elif any(k in t for k in ["hackathon", "competition"]):
        reply = "Visit the Hackathon Hub tab to explore event platforms, save an event and create a 7-step preparation checklist. Always verify the event details on its official page."
    elif any(k in t for k in ["timetable", "time table", "routine", "schedule", "weekly plan", "daily plan"]):
        if career:
            reply = CAREERS[career]["plan"]
        else:
            reply = "Try this simple routine: 1) 30–45 minutes to revise class topics, 2) a short break, 3) 30 minutes of practice, and 4) 10 minutes to plan tomorrow. Adjust the timing to your school or college schedule."
    elif any(k in t for k in ["book", "books", "refer", "reading"]):
        reply = CAREERS[career]["books"] if career else "Tell me your career path (for example Engineering, UPSC, Medical, Commerce or Law), and I can suggest beginner-friendly books."
    elif any(k in t for k in ["skill", "skills", "learn", "improve"]):
        reply = CAREERS[career]["skills"] if career else "Useful skills for many careers include communication, problem-solving, digital literacy, teamwork and time management. Tell me your career interest for a focused list."
    elif any(k in t for k in ["goal", "goals", "aim", "future", "career", "guide", "about"]):
        reply = CAREERS[career]["about"] + "\n\n" + CAREERS[career]["skills"] if career else "I can help you explore Engineering, Medical, UPSC, Commerce, Law, Arts and Design, or another path. Tell me what subjects or activities you enjoy."
    elif career:
        info = CAREERS[career]
        reply = info["about"] + "\n\nSkills to build: " + info["skills"] + "\n\nBeginner reading: " + info["books"] + "\n\nStudy routine: " + info["plan"]
    else:
        reply = f"I'm still learning, {greeting}but I can help with career choices, skills, beginner books, study routines and hackathon preparation. Please tell me your career interest or ask one of those questions."
    return jsonify(reply=reply)

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
    
