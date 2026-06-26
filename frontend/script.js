const API="http://127.0.0.1:5000";
async function chat(){
 let text=document.getElementById("inputText").value;
 let response=await fetch(`${API}/chat`,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({question:text})});
 let data=await response.json();
 document.getElementById("output").innerText=data.response;
}
async function summarize(){
 let text=document.getElementById("inputText").value;
 let response=await fetch(`${API}/summarize`,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({text:text})});
 let data=await response.json();
 document.getElementById("output").innerText=data.summary;
}
async function notes(){
 let text=document.getElementById("inputText").value;
 let response=await fetch(`${API}/notes`,{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({text:text})});
 let data=await response.json();
 document.getElementById("output").innerText=data.notes;
}