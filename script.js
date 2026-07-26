async function senddata(){
    const name=document.getElementById("name").value.trim();
    const crushname=document.getElementById("crushname").value.trim();

    if(name===""||crushname===""){
        alert("Please enter both names.");
        return;
    }

    const resultBox = document.getElementById("result");
    resultBox.innerText = "Calculating... 💗";

    try {
        const response=await fetch("http://127.0.0.1:8000/registers",{
            method:"POST",
            headers:{"Content-Type":"application/json"},
            body:JSON.stringify({name, crushname})
        });

        const data = await response.json();
        resultBox.innerText = data.message + " 💕";
    } catch (error) {
        resultBox.innerText = "Something went wrong. Please try again. 💔";
    }

    document.getElementById("name").value="";
    document.getElementById("crushname").value="";
}