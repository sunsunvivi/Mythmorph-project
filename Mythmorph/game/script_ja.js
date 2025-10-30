let vocabData = {};
let score = 0;
let gameTime = 90; // 90 วินาทีต่อเกม
let gameTimer;
let timeLeft;

fetch('vocab_th_to_ja.json')
    .then(res => res.json())
    .then(data => {
        vocabData = data;
        startGame();
        setupGiveUp(); // ตั้งค่าปุ่ม Give Up
    })
    .catch(err => console.error('โหลดไฟล์ vocab ไม่ได้', err));

function startGame() {
    score = 0;
    timeLeft = gameTime;
    document.getElementById('score').innerText = `SCORE : ${score}`;
    document.getElementById('timer').innerText = `TIMER : ${formatTime(timeLeft)}`;

    // เริ่มจับเวลาเกม
    clearInterval(gameTimer);
    gameTimer = setInterval(() => {
        timeLeft--;
        document.getElementById('timer').innerText = `TIMER : ${formatTime(timeLeft)}`;

        if (timeLeft <= 0) {
            clearInterval(gameTimer);
            gameOver();
        }
    }, 1000);

    nextQuestion();
}

function nextQuestion() {
    if (timeLeft <= 0) return; // กันเผื่อเวลาเป็นศูนย์แล้วกดต่อ

    const words = Object.keys(vocabData);
    if (words.length < 4) {
        console.error('คำศัพท์ต้องมีอย่างน้อย 4 คำ');
        return;
    }

    const randomWord = words[Math.floor(Math.random() * words.length)];
    const correctAnswer = vocabData[randomWord];

    // สุ่มตัวเลือกไม่ซ้ำ
    let choices = new Set([correctAnswer]);
    while (choices.size < 4) {
        const rand = vocabData[words[Math.floor(Math.random() * words.length)]];
        choices.add(rand);
    }
    choices = shuffleArray(Array.from(choices));

    // แสดงคำถาม
    document.getElementById('question').innerText = `คำว่า "${randomWord}" แปลว่าอะไร?`;
    const choicesContainer = document.getElementById('choices');
    choicesContainer.innerHTML = '';

    choices.forEach(choice => {
        const btn = document.createElement('div');
        btn.classList.add('choice');
        btn.innerText = choice;
        btn.onclick = () => checkAnswer(choice, correctAnswer, btn);
        choicesContainer.appendChild(btn);
    });
}

function checkAnswer(selected, correct, btn) {
    if (selected === correct) {
        btn.classList.add('correct');
        score++;
    } else {
        btn.classList.add('wrong');
        // เน้นคำตอบที่ถูก
        document.querySelectorAll('.choice').forEach(b => {
            if (b.innerText === correct) {
                b.classList.add('correct');
            }
        });
    }

    document.getElementById('score').innerText = `คะแนน: ${score}`;
    setTimeout(nextQuestion, 1500);
}

function shuffleArray(array) {
    for (let i = array.length - 1; i > 0; i--) {
        const j = Math.floor(Math.random() * (i + 1));
        [array[i], array[j]] = [array[j], array[i]];
    }
    return array;
}

// ฟังก์ชัน Game Over
function gameOver() {
    clearInterval(gameTimer); // หยุดเวลา
    localStorage.setItem("score", score); // เก็บคะแนน
    window.location.href = "gameover.html"; // ไปหน้า Game Over
}

// แปลงเวลา 90 → 1:30
function formatTime(seconds) {
    const m = Math.floor(seconds / 60);
    const s = seconds % 60;
    return `${m}:${s.toString().padStart(2, '0')}`;
}

// ตั้งค่าปุ่ม Give Up
function setupGiveUp() {
    const giveUpBtn = document.querySelectorAll('.home-btn')[1]; // ปุ่ม Give Up
    giveUpBtn.addEventListener('click', gameOver);
}
