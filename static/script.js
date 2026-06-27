function startCamera(){

    document.getElementById("camera").src="/video";

    document.getElementById("status").innerHTML="🟢 ON";

}

function stopCamera(){

    document.getElementById("camera").src="";

    document.getElementById("status").innerHTML="🔴 OFF";

}

function updateTime(){

    const now=new Date();

    document.getElementById("datetime").innerHTML=

    now.toLocaleString();

}

setInterval(updateTime,1000);

updateTime();