const area = document.getElementById('captcha-area');
const canvas = document.getElementById('path');
const ctx = canvas.getContext('2d');

let movements = [];
let startTime = Date.now();
let lastPos = null;

ctx.clearRect(0,0,canvas.width,canvas.height);

area.addEventListener('mousemove', (e) => {
    const time = Date.now() - startTime;
    const pos = {x: e.offsetX, y: e.offsetY, t: time};
    movements.push(pos);

    if (lastPos) {
        ctx.beginPath();
        ctx.moveTo(lastPos.x, lastPos.y);
        ctx.lineTo(pos.x, pos.y);
        ctx.strokeStyle = "#FF0000";
        ctx.lineWidth = 2;
        ctx.stroke();
        ctx.closePath();
    }
    lastPos = pos;
});

area.addEventListener('mouseleave', async () => {
    if (movements.length < 5) return;

    const response = await fetch('/submit', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({movements})
    });

    const data = await response.json();
    document.getElementById('result').innerText = 
        data.human ? "Human detected ✅" : "Bot detected ❌";

    movements = [];
    lastPos = null;
    ctx.clearRect(0,0,canvas.width,canvas.height);
});
