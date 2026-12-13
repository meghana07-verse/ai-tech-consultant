import http from "node:http";
import { URL } from "node:url";

type Email = { id?: string; subject: string; body: string; from?: string };
type Feedback = { email: Email; draft: string; finalReply: string; unchanged: boolean };
const API = process.env.KNOWLEDGE_API_URL ?? "http://127.0.0.1:8000";
const history: Feedback[] = [];
function kind(subject: string, body: string): string {
  const text=(subject+" "+body).toLowerCase();
  if (/refund|cancel|billing|payment/.test(text)) return "billing";
  if (/complaint|angry|poor service|problem/.test(text)) return "complaint";
  if (/quote|price|cost|proposal/.test(text)) return "pricing";
  if (/meeting|call|schedule/.test(text)) return "meeting";
  return "how-to";
}
async function draft(email: Email) {
  const k=kind(email.subject,email.body);
  let knowledge="";
  try { const r=await fetch(`${API}/ask`,{method:"POST",headers:{"content-type":"application/json"},body:JSON.stringify({question:email.body})}); const data=await r.json() as {answer?:string}; knowledge=data.answer??""; } catch { knowledge="Knowledge Brain is unavailable. Please verify the answer manually."; }
  const reply=`Hello,\n\nThank you for contacting us about: ${email.subject}.\n\n${knowledge || "We have received your message and will review it."}\n\nIf this does not resolve your question, please reply and our team will help.\n\nKind regards,\nCustomer Support`;
  return {kind:k,draft:reply,knowledge};
}
const server=http.createServer(async(req,res)=>{
  res.setHeader("content-type","application/json");
  if(req.method==="GET" && new URL(req.url??"/","http://localhost").pathname==="/health"){res.end(JSON.stringify({status:"healthy",service:"Inbox Agent"}));return;}
  if(req.method==="POST" && req.url==="/draft"){let raw="";for await(const c of req)raw+=c;try{const email=JSON.parse(raw) as Email;if(!email.subject||!email.body)throw new Error("subject and body are required");const result=await draft(email);res.end(JSON.stringify({email, ...result, requiresHumanApproval:true}));}catch(e){res.statusCode=400;res.end(JSON.stringify({error:String(e)}));}return;}
  if(req.method==="POST" && req.url==="/feedback"){let raw="";for await(const c of req)raw+=c;try{const item=JSON.parse(raw) as Feedback;item.unchanged=item.draft.trim()===item.finalReply.trim();history.push(item);const k=kind(item.email.subject,item.email.body);const streak=history.slice().reverse().filter(x=>x.unchanged&&kind(x.email.subject,x.email.body)===k).length;res.end(JSON.stringify({saved:true,kind:k,unchangedStreak:streak,autonomousSendingEnabled:false,message:"Feedback saved. Auto-send remains disabled in this safe starter version."}));}catch(e){res.statusCode=400;res.end(JSON.stringify({error:String(e)}));}return;}
  res.statusCode=404;res.end(JSON.stringify({error:"Not found"}));
});
const PORT = Number(process.env.PORT ?? 3000);

server.listen(PORT, "0.0.0.0", () =>
  console.log(`Inbox Agent running on port ${PORT}`)
);
