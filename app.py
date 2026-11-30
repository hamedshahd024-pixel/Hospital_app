from flask import Flask
app = Flask(__name__)

CSS = """
*{box-sizing:border-box;margin:0;font-family:Tahoma,sans-serif}
body{background:#eef5fb;color:#0f2a43;padding-bottom:60px}
body.dk{background:#0b1520;color:#dbe8f5}
.hd{background:linear-gradient(90deg,#0369a1,#38bdf8);color:#fff;padding:14px;font-weight:bold;display:flex;justify-content:space-between;align-items:center;gap:6px}
.tabs{display:flex;gap:6px;overflow-x:auto;padding:8px}
.tab{white-space:nowrap;border:0;border-radius:18px;padding:8px 14px;background:#fff;color:#0369a1;font-size:14px}
.tab.on{background:#0369a1;color:#fff}
.cd{background:#fff;color:#0f2a43;border-radius:16px;padding:14px;margin:10px;box-shadow:0 3px 12px #0002;animation:in .4s}
.c{text-align:center}
@keyframes in{from{opacity:0;transform:translateY(10px)}to{opacity:1;transform:none}}
.cd input,.cd select,.cd textarea{width:100%;padding:10px;margin:4px 0;border:1px solid #7dd3fc;border-radius:10px;font-size:14px}
.bt{width:100%;padding:11px;margin:4px 0;border:0;border-radius:12px;background:#0284c7;color:#fff;font-size:15px}
.sm{border:0;border-radius:10px;padding:5px 10px;background:#fff;color:#0369a1}
.rw{padding:9px;margin:5px 0;border-radius:10px;background:#e0f2fe;font-size:14px}
.bd{display:inline-block;width:56px;height:46px;line-height:46px;margin:4px;border-radius:10px;color:#fff;text-align:center;font-size:13px}
.al{background:#dc2626;color:#fff;margin:8px 10px;padding:10px;border-radius:12px;animation:bl 1.2s infinite}
@keyframes bl{50%{opacity:.6}}
#tt{position:fixed;bottom:14px;left:50%;transform:translateX(-50%);background:#0f2a43;color:#fff;padding:10px 16px;border-radius:14px;opacity:0;transition:.4s;z-index:9;font-size:14px}
"""

BODY = """<div id="app"></div><div id="tt"></div>"""
JS1 = """
function $(i){return document.getElementById(i)}
function L(k,d){return JSON.parse(localStorage.getItem(k)||'null')||d}
var DP=['طوارئ','عظام','أطفال','باطنة'],BT=['A+','A-','B+','B-','O+','O-','AB+','AB-'],RO=['m','d','n'],RN={m:'👑 مدير',d:'🩺 دكتور',n:'💉 ممرضة'},SH=['صباحي 8-16','مسائي 16-24','ليلي 0-8'],SA=['متاحة 🟢','في الطريق 🟡','وصلت ✅'],SO=['فاضية 🟢','شغالة 🔴','تنضيف 🟡'],SVN=['','حرجة 🔴','متوسطة 🟡','بسيطة 🟢'];
var TABS=[['dash','🏥 الأقسام','mdn'],['er','🚨 الطوارئ','mdn'],['pat','👤 المرضى','mdn'],['dc','🩺 الأطباء','md'],['am','🚑 الإسعاف','mn'],['or','🔪 العمليات','md'],['ph','💊 الصيدلية','mn'],['bl','🩸 بنك الدم','mdn'],['ap','📅 المواعيد','md'],['st','📊 الإحصائيات','m']];
function init(){var b={},bl={};DP.forEach(function(d){b[d]=[null,null,null,null,null,null,null,null]});BT.forEach(function(t){bl[t]=12});
return{c:1,p:[],b:b,bl:bl,out:0,ap:[],ph:[{n:'باراسيتامول',q:50,e:'2027-06-01'},{n:'أنسولين',q:8,e:'2026-12-10'},{n:'مضاد حيوي',q:30,e:'2027-01-15'}],am:[{n:'عربية 1',s:0,a:''},{n:'عربية 2',s:0,a:''},{n:'عربية 3',s:0,a:''}],or:[{r:'غرفة 1',s:0,o:''},{r:'غرفة 2',s:0,o:''}],dc:[{n:'د. أحمد',d:'عظام',s:0},{n:'د. منى',d:'أطفال',s:1},{n:'د. كريم',d:'باطنة',s:2}]}}
var H=L('H',null)||init(),role=sessionStorage.getItem('role')||'',cur='dash',sp=0,V={};
function sv(){localStorage.setItem('H',JSON.stringify(H))}
function toast(m){var t=$('tt');t.textContent=m;t.style.opacity=1;setTimeout(function(){t.style.opacity=0},2800)}
function act(){return H.p.filter(function(p){return !p.o})}
function gp(id){return H.p.filter(function(p){return p.id==id})[0]}
function fr(d){return H.b[d].filter(function(x){return x==null}).length}
function lg(i){role=RO[i];sessionStorage.setItem('role',role);cur='dash';R()}
function lo(){role='';sessionStorage.removeItem('role');R()}
function dm(){document.body.classList.toggle('dk')}
function tb(i){cur=TABS[i][0];sp=0;R()}
function of(id){sp=id;cur='pat';R()}
function al(){var h='';DP.forEach(function(d){if(fr(d)/8<0.2)h+='<div class="al">🚨 إنذار زحمة: قسم '+d+' فاضل فيه '+fr(d)+' أسرّة بس!</div>'});
BT.forEach(function(t){if(H.bl[t]<5)h+='<div class="al">🩸 نداء عاجل: فصيلة '+t+' قليلة ('+H.bl[t]+' كيس)</div>'});
H.ph.forEach(function(x){if(x.q<10)h+='<div class="al">💊 '+x.n+' قرب يخلص ('+x.q+')</div>'});return h}
function R(){var a=$('app');
if(!role){a.innerHTML='<div class="cd c"><h2>🏥 مستشفى النور</h2><p>سجّلي دخول كـ:</p><button class="bt" onclick="lg(0)">👑 مدير</button><button class="bt" onclick="lg(1)">🩺 دكتور</button><button class="bt" onclick="lg(2)">💉 ممرضة</button></div>';return}
if(!TABS.some(function(t){return t[0]==cur&&t[2].indexOf(role)>-1}))cur='dash';
a.innerHTML='<div class="hd"><span>🏥 مستشفى النور | '+RN[role]+'</span><span><button class="sm" onclick="dm()">🌙</button> <button class="sm" onclick="lo()">خروج</button></span></div><div class="tabs">'+TABS.map(function(t,i){return t[2].indexOf(role)>-1?'<button class="tab'+(cur==t[0]?' on':'')+'" onclick="tb('+i+')">'+t[1]+'</button>':''}).join('')+'</div>'+al()+'<div id="mx">'+V[cur]()+'</div>';
if(cur=='pat'&&sp)chp();if(cur=='st')chs()}
"""
JS1b = """
V.dash=function(){return DP.map(function(d,k){var f=fr(d),c=f/8<0.2?'#dc2626':f/8<0.5?'#f59e0b':'#16a34a';return '<div class="cd"><b>'+d+'</b> <span style="color:'+c+'">● '+f+' سرير فاضي من 8</span><div>'+H.b[d].map(function(x,i){var p=x?gp(x):null;return '<span class="bd" style="background:'+(x?'#dc2626':'#16a34a')+'" onclick="bo('+k+','+i+')">'+(p?p.n.slice(0,3):'🛏')+'</span>'}).join('')+'</div></div>'}).join('')}
function bo(k,i){var x=H.b[DP[k]][i];if(x)of(x);else toast('السرير فاضي 🛏')}
V.er=function(){var q=act().sort(function(a,b){return a.v-b.v||a.t-b.t});
return '<div class="cd"><h3>🚨 استقبال طوارئ</h3><input id="iN" placeholder="اسم المريض"><input id="iA" type="number" placeholder="السن"><select id="iD">'+DP.map(function(d,i){return '<option value="'+i+'">'+d+'</option>'}).join('')+'</select><select id="iV"><option value="1">حرجة</option><option value="2">متوسطة</option><option value="3">بسيطة</option></select><button class="bt" onclick="adP()">➕ استقبال المريض</button></div><div class="cd"><h3>طابور الانتظار (الحرج الأول)</h3>'+(q.map(function(p,i){return '<div class="rw" onclick="of('+p.id+')">'+SVN[p.v]+' <b>'+p.n+'</b> - '+p.d+' <small>انتظار ~'+i*10+' د</small></div>'}).join('')||'<p>مفيش مرضى</p>')+'</div>'}
function adP(){var n=$('iN').value.trim(),a=+$('iA').value,k=+$('iD').value;if(!n||!a){toast('اكتبي الاسم والسن');return}
var p={id:H.c++,n:n,a:a,d:DP[k],v:+$('iV').value,t:Date.now(),vt:[],md:[],lb:'',nt:'',ts:0,bd:-1,o:0},i=H.b[p.d].indexOf(null);
if(i>-1){H.b[p.d][i]=p.id;p.bd=i}else toast('مفيش سرير فاضي في '+p.d);
H.p.push(p);sv();R()}
"""
JS2 = """
function dg(v){return v.h>120||v.h<50||v.t>39||v.g>300||v.g<60||v.b>180}
function pl(s){var a=act().filter(function(p){return p.n.indexOf(s)>-1||String(p.id)==s});return a.length?a.map(function(p){return '<div class="rw" onclick="of('+p.id+')">#'+p.id+' <b>'+p.n+'</b> - '+p.d+' '+SVN[p.v]+'</div>'}).join(''):'<p>مفيش مرضى</p>'}
function sr(){$('pq').innerHTML=pl($('iS').value.trim())}
V.pat=function(){return sp?file():'<div class="cd"><input id="iS" placeholder="🔍 ابحثي بالاسم أو الرقم" oninput="sr()"><div id="pq">'+pl('')+'</div></div>'}
function file(){var p=gp(sp),d=Math.max(1,Math.ceil((Date.now()-p.t)/86400000));
return '<div style="padding:10px"><button class="sm" onclick="sp=0;R()">⬅️ رجوع</button></div><div class="cd"><h3>👤 '+p.n+' ('+p.a+' سنة)</h3><p>'+p.d+' | سرير '+(p.bd>-1?p.bd+1:'بدون')+' | '+SVN[p.v]+'</p></div>'+
'<div class="cd"><h3>❤️ المؤشرات الحيوية</h3><input id="iB" type="number" placeholder="الضغط الانقباضي"><input id="iG" type="number" placeholder="السكر"><input id="iT" type="number" step="0.1" placeholder="الحرارة"><input id="iH" type="number" placeholder="النبض"><button class="bt" onclick="addV()">حفظ القراءة</button><canvas id="vc" width="300" height="120"></canvas>'+p.vt.slice(-5).map(function(v){return '<div class="rw" style="background:'+(dg(v)?'#fecaca':'#dcfce7')+'">ضغط '+v.b+' | سكر '+v.g+' | حرارة '+v.t+' | نبض '+v.h+'</div>'}).join('')+'</div>'+
'<div class="cd"><h3>💊 الأدوية والجرعات</h3><input id="iM" placeholder="اسم الدواء"><input id="iK" type="time"><button class="bt" onclick="addM()">إضافة جرعة</button>'+p.md.map(function(m){return '<div class="rw">'+m.n+' - الساعة '+m.t+'</div>'}).join('')+'</div>'+
'<div class="cd"><h3>🧪 تحاليل وملاحظات</h3><textarea id="iL" rows="2" placeholder="التحاليل والأشعة">'+p.lb+'</textarea><textarea id="iO" rows="2" placeholder="ملاحظات الدكتور">'+p.nt+'</textarea><input id="iC" type="number" placeholder="تكلفة الفحوصات" value="'+p.ts+'"><button class="bt" onclick="saveN()">حفظ</button></div>'+
'<div class="cd"><h3>🧾 الحساب</h3><p>'+d+' يوم × 800 + فحوصات '+p.ts+' = <b>'+(d*800+p.ts)+' ج</b></p><button class="bt" style="background:#16a34a" onclick="disch()">✅ خروج المريض وتحميل التقرير</button></div>'}
function addV(){var p=gp(sp),v={b:+$('iB').value,g:+$('iG').value,t:+$('iT').value,h:+$('iH').value};if(!v.h){toast('اكتبي النبض على الأقل');return}
p.vt.push(v);sv();if(dg(v))toast('⚠️ قراءة خطر!');R()}
function addM(){var p=gp(sp),n=$('iM').value.trim(),t=$('iK').value;if(!n||!t){toast('اكتبي الدواء والوقت');return}p.md.push({n:n,t:t,l:''});sv();R()}
function saveN(){var p=gp(sp);p.lb=$('iL').value;p.nt=$('iO').value;p.ts=+$('iC').value||0;sv();toast('اتحفظ ✅');R()}
function disch(){var p=gp(sp);p.o=1;if(p.bd>-1)H.b[p.d][p.bd]=null;H.out++;sv();report(p);sp=0;R()}
function report(p){var c=document.createElement('canvas');c.width=600;c.height=420;var x=c.getContext('2d');x.fillStyle='#fff';x.fillRect(0,0,600,420);x.strokeStyle='#0284c7';x.lineWidth=6;x.strokeRect(8,8,584,404);x.fillStyle='#0369a1';x.textAlign='center';x.font='bold 28px Tahoma';x.fillText('مستشفى النور - تقرير خروج',300,60);x.fillStyle='#0f2a43';x.font='20px Tahoma';
var d=Math.max(1,Math.ceil((Date.now()-p.t)/86400000)),ln=['المريض: '+p.n+' ('+p.a+' سنة)','القسم: '+p.d,'مدة الإقامة: '+d+' يوم','الأدوية: '+(p.md.map(function(m){return m.n}).join('، ')||'—'),'ملاحظات: '+(p.nt||'—'),'التكلفة: '+(d*800+p.ts)+' ج'];
ln.forEach(function(t,i){x.fillText(t,300,120+i*45)});var a=document.createElement('a');a.href=c.toDataURL();a.download='report'+p.id+'.png';a.click()}
"""
JS3 = """
function opt(a){return a.map(function(x,i){return '<option value="'+i+'">'+x+'</option>'}).join('')}
V.dc=function(){return (role=='m'?'<div class="cd"><h3>➕ إضافة دكتور</h3><input id="iN" placeholder="الاسم"><select id="iD">'+opt(DP)+'</select><select id="iS">'+opt(SH)+'</select><button class="bt" onclick="adD()">إضافة</button></div>':'')+'<div class="cd"><h3>🩺 الأطباء والورديات</h3>'+H.dc.map(function(d){return '<div class="rw">'+d.n+' - '+d.d+' - '+SH[d.s]+'</div>'}).join('')+'</div>'}
function adD(){var n=$('iN').value.trim();if(!n){toast('اكتبي الاسم');return}H.dc.push({n:'د. '+n,d:DP[+$('iD').value],s:+$('iS').value});sv();R()}
V.am=function(){return '<div class="cd"><h3>🚑 طلب إسعاف</h3><input id="iA" placeholder="العنوان"><button class="bt" onclick="rq()">اطلبي أقرب عربية</button>'+H.am.map(function(a,i){return '<div class="rw">'+a.n+' - '+SA[a.s]+(a.a?' - '+a.a:'')+(a.s?' <button class="sm" onclick="nx('+i+')">تحديث الحالة</button>':'')+'</div>'}).join('')+'</div>'}
function rq(){var a=$('iA').value.trim(),c=H.am.filter(function(x){return x.s==0})[0];if(!a){toast('اكتبي العنوان');return}if(!c){toast('كل العربيات مشغولة');return}c.s=1;c.a=a;sv();R()}
function nx(i){var c=H.am[i];c.s++;if(c.s>2){c.s=0;c.a=''}sv();R()}
V.or=function(){return '<div class="cd"><h3>🔪 غرف العمليات</h3>'+H.or.map(function(o,i){return '<div class="rw">'+o.r+' - '+SO[o.s]+(o.o?' - '+o.o:'')+'<br>'+(o.s==0?'<input id="oo'+i+'" placeholder="اسم العملية"><button class="sm" onclick="oc('+i+')">ابدأ</button>':'<button class="sm" onclick="oc('+i+')">'+(o.s==1?'خلصت':'تم التنضيف')+'</button>')+'</div>'}).join('')+'</div>'}
function oc(i){var o=H.or[i];if(o.s==0){var n=$('oo'+i).value.trim();if(!n){toast('اكتبي العملية');return}o.o=n;o.s=1}else if(o.s==1)o.s=2;else{o.s=0;o.o=''}sv();R()}
V.ph=function(){return '<div class="cd"><h3>💊 المخزون</h3>'+H.ph.map(function(x,i){var ex=new Date(x.e)<new Date(Date.now()+2592000000);return '<div class="rw">'+x.n+' - كمية '+x.q+(ex?' ⚠️ ينتهي '+x.e:'')+' <button class="sm" onclick="pq('+i+',-1)">صرف</button> <button class="sm" onclick="pq('+i+',10)">+10</button></div>'}).join('')+'<input id="iN" placeholder="دواء جديد"><input id="iQ" type="number" placeholder="الكمية"><input id="iE" type="date"><button class="bt" onclick="adMed()">إضافة</button></div>'}
function pq(i,d){H.ph[i].q=Math.max(0,H.ph[i].q+d);sv();R()}
function adMed(){var n=$('iN').value.trim(),q=+$('iQ').value,e=$('iE').value;if(!n||!q||!e){toast('كملي البيانات');return}H.ph.push({n:n,q:q,e:e});sv();R()}
"""
JS4 = """
V.bl=function(){return '<div class="cd"><h3>🩸 بنك الدم</h3>'+BT.map(function(t,i){return '<div class="rw">'+t+': <b style="color:'+(H.bl[t]<5?'#dc2626':'#16a34a')+'">'+H.bl[t]+' كيس</b> <button class="sm" onclick="bq('+i+',-1)">صرف</button> <button class="sm" onclick="bq('+i+',1)">تبرع +1</button></div>'}).join('')+'</div>'}
function bq(i,d){var t=BT[i];H.bl[t]=Math.max(0,H.bl[t]+d);sv();R()}
V.ap=function(){return '<div class="cd"><h3>📅 حجز موعد عيادة</h3><input id="iN" placeholder="اسم المريض"><select id="iD">'+opt(H.dc.map(function(d){return d.n+' - '+d.d}))+'</select><input id="iT" type="datetime-local"><button class="bt" onclick="adA()">احجزي</button>'+H.ap.map(function(a){return '<div class="rw">📅 '+a.p+' عند '+a.d+' - '+a.t.replace('T',' ')+'</div>'}).join('')+'</div>'}
function adA(){var n=$('iN').value.trim(),t=$('iT').value;if(!n||!t){toast('كملي البيانات');return}var d=H.dc[+$('iD').value];H.ap.push({p:n,d:d.n,t:t});sv();R()}
V.st=function(){return '<div class="cd"><h3>📊 إحصائيات</h3><p>مرضى حاليين: '+act().length+' | خرجوا: '+H.out+' | مواعيد: '+H.ap.length+'</p><canvas id="sc" width="300" height="160"></canvas></div>'}
function chs(){var x=$('sc').getContext('2d');DP.forEach(function(d,i){var n=8-fr(d),h=n/8*110;x.fillStyle='#0284c7';x.fillRect(15+i*70,130-h,40,h);x.fillStyle='#0f2a43';x.fillText(d+' '+n,15+i*70,148)})}
function chp(){var p=gp(sp),c=$('vc');if(!c)return;var x=c.getContext('2d'),a=p.vt.slice(-8);x.strokeStyle='#dc2626';x.beginPath();a.forEach(function(v,i){var X=10+i*40,Y=110-Math.min(v.h,200)/200*100;if(i)x.lineTo(X,Y);else x.moveTo(X,Y)});x.stroke()}
setInterval(function(){var n=new Date(),t=('0'+n.getHours()).slice(-2)+':'+('0'+n.getMinutes()).slice(-2);act().forEach(function(p){p.md.forEach(function(m){if(m.t==t&&m.l!=t){m.l=t;toast('💊 جرعة '+m.n+' للمريض '+p.n)}})})},20000);
R();
"""

@app.route('/')
def index():
    return '<html lang="ar" dir="rtl"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><style>' + CSS + '</style></head><body>' + BODY + '<script>' + JS1 + JS1b + JS2 + JS3 + JS4 + '</script></body></html>'

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5000)
