const bgMusic = document.getElementById("bgMusic");
const musicBtn = document.getElementById("musicBtn");

// เริ่มต้น: ปิดเสียง
let isPlaying = false;

musicBtn.addEventListener("click", () => {
  if (isPlaying) {
    bgMusic.pause();
    musicBtn.textContent = "🔇 Music Off";
  } else {
    bgMusic.play();
    musicBtn.textContent = "🔊 Music On";
  }
  isPlaying = !isPlaying;
});
