# Run by build.py (exec) after home_patch.py. First run goes straight into the manual setup wizard:
# no "choose how to set up" screen and no AI import screens. Works on the global `t` (page).

# ---- W1. the setup screen only ever shows the wizard ----
a = t.index("  if(ob.mode==='choose'){")
z = t.index("  else if(ob.mode==='wiz')h=renderWiz();")
if a > z:
    sys.exit('FAIL [wz screens]: setup screens are not in the expected order')
t = t[:a] + t[z:].replace('  else if(', '  if(', 1)
t = rep(t, "{ob={mode:'choose',files:[],busy:false,err:'',draft:null,prev:'choose',prov:'gemini',key:''};",
        "{if(!wz)wz=newWz();ob={mode:'wiz',files:[],busy:false,err:'',draft:null,prev:'wiz',prov:'gemini',key:''};", label='wz start')

# ---- W2. step 1 explains the four steps, and has no Back button (there is nothing before it) ----
t = rep(t, "hd('Semester','When this term starts and ends, and the attendance you have to keep. Most colleges ask for 75%.')",
        "hd('Set up your timetable','Four short steps: semester dates, subjects, weekly timetable and holidays. Start with when this term runs and the attendance you have to keep. Most colleges ask for 75%.')", label='wz step 1')
t = rep(t, "${st===1?back():`<button data-act=\"wz-back\"", "${st===1?'':`<button data-act=\"wz-back\"", label='wz no back')

# ---- W3. the name typed on the welcome page is filled into step 1 ----
t = rep(t, "else localStorage.removeItem(NK)}catch(e){}\n",
        "else localStorage.removeItem(NK)}catch(e){}\n"
        " try{if(n&&typeof wz!=='undefined'&&wz&&typeof ob!=='undefined'&&ob&&ob.mode==='wiz'&&wz.step===1){wz.name=n;renderOnb()}}catch(e){}\n", label='wz name')
