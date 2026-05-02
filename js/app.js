// ─── State ───────────────────────────────────────────────────────────────────
let game = null;
let selectedAnswer = null;

const CATEGORY_META = {
  geography: { label: "Geography",  icon: "🗺️",  color: "var(--geo)" },
  culture:   { label: "Culture",    icon: "🎭",  color: "var(--cult)" },
  fashion:   { label: "Fashion",    icon: "👗",  color: "var(--fash)" },
  cuisine:   { label: "Cuisine",    icon: "🍽️",  color: "var(--cuis)" },
};

// ─── Screens ─────────────────────────────────────────────────────────────────
function showScreen(id) {
  document.querySelectorAll(".screen").forEach(s => s.classList.remove("active"));
  document.getElementById(id).classList.add("active");
}

// ─── Welcome ─────────────────────────────────────────────────────────────────
document.getElementById("btn-start").addEventListener("click", () => showScreen("screen-setup"));

// ─── Setup ───────────────────────────────────────────────────────────────────
const difficultySlider  = document.getElementById("difficulty");
const difficultyDisplay = document.getElementById("difficulty-display");
const difficultyDesc    = document.getElementById("difficulty-desc");

const DIFFICULTY_LABELS = ["Wanderer", "Explorer", "Traveller", "Connoisseur", "Expert"];
const DIFFICULTY_DESCS  = [
  "Perfect for beginners – easy and fun!",
  "A little more thought required.",
  "You'll need to know your European trivia.",
  "Only seasoned travellers will shine here.",
  "Truly elite knowledge tested!",
];

function updateDifficultyUI() {
  const val = parseInt(difficultySlider.value);
  difficultyDisplay.textContent = `Level ${val} – ${DIFFICULTY_LABELS[val - 1]}`;
  difficultyDesc.textContent = DIFFICULTY_DESCS[val - 1];
  document.documentElement.style.setProperty("--difficulty-progress", `${(val / 5) * 100}%`);
}
difficultySlider.addEventListener("input", updateDifficultyUI);
updateDifficultyUI();

const roundBtns = document.querySelectorAll(".round-btn");
let selectedRounds = 3;
roundBtns.forEach(btn => {
  btn.addEventListener("click", () => {
    roundBtns.forEach(b => b.classList.remove("selected"));
    btn.classList.add("selected");
    selectedRounds = parseInt(btn.dataset.rounds);
  });
});

document.getElementById("btn-play").addEventListener("click", () => {
  const difficulty  = parseInt(difficultySlider.value);
  const categories  = Array.from(document.querySelectorAll(".cat-checkbox:checked")).map(c => c.value);

  if (categories.length === 0) {
    shakeElement(document.querySelector(".category-grid"));
    showToast("Please select at least one category!");
    return;
  }

  game = new TriviaGame({ difficulty, rounds: selectedRounds, categories });
  game.loadRound();
  renderQuestion();
  showScreen("screen-game");
});

// ─── Game screen ─────────────────────────────────────────────────────────────
function renderQuestion() {
  const q        = game.getCurrentQuestion();
  const progress = game.getProgress();

  // Header
  document.getElementById("round-label").textContent   = `Round ${progress.round} of ${progress.totalRounds}`;
  document.getElementById("q-counter").textContent     = `Question ${progress.questionNum} / ${progress.totalQuestions}`;
  document.getElementById("score-display").textContent = progress.totalScore.toLocaleString();

  // Streak
  const streakEl = document.getElementById("streak-display");
  if (progress.streak >= 2) {
    streakEl.textContent = `🔥 ${progress.streak} streak`;
    streakEl.className = "streak-badge active";
  } else {
    streakEl.textContent = "";
    streakEl.className = "streak-badge";
  }

  // Multiplier
  const mult = Math.min(1 + progress.streak * 0.1, 3.0);
  const multEl = document.getElementById("multiplier-display");
  if (mult > 1.0) {
    multEl.textContent = `${mult.toFixed(1)}×`;
    multEl.className = "multiplier-badge active";
  } else {
    multEl.textContent = "";
    multEl.className = "multiplier-badge";
  }

  // Progress bar
  const pct = ((progress.questionNum - 1) / progress.totalQuestions) * 100;
  document.getElementById("progress-bar-fill").style.width = `${pct}%`;

  // Category badge
  const meta = CATEGORY_META[q.category];
  const catEl = document.getElementById("category-badge");
  catEl.textContent = `${meta.icon} ${meta.label}`;
  catEl.style.background = meta.color;

  // Difficulty pip
  document.getElementById("difficulty-pips").innerHTML =
    Array.from({ length: 5 }, (_, i) =>
      `<span class="pip${i < q.difficulty ? " filled" : ""}"></span>`
    ).join("");

  // Question
  document.getElementById("question-text").textContent = q.question;

  // Answers
  const container = document.getElementById("answers-container");
  container.innerHTML = "";
  selectedAnswer = null;

  if (q.type === "truefalse") {
    ["True", "False"].forEach(opt => container.appendChild(buildAnswerBtn(opt)));
  } else {
    q.options.forEach(opt => container.appendChild(buildAnswerBtn(opt)));
  }

  // Hide feedback
  document.getElementById("feedback-panel").classList.remove("visible", "correct", "incorrect");
  document.getElementById("btn-next").style.display = "none";

  // Animate in
  document.getElementById("question-card").classList.remove("slide-in");
  void document.getElementById("question-card").offsetWidth;
  document.getElementById("question-card").classList.add("slide-in");
}

function buildAnswerBtn(text) {
  const btn = document.createElement("button");
  btn.className = "answer-btn";
  btn.textContent = text;
  btn.addEventListener("click", () => handleAnswer(text, btn));
  return btn;
}

function handleAnswer(answer, clickedBtn) {
  if (game.answered) return;

  const result = game.submitAnswer(answer);
  selectedAnswer = answer;

  // Style buttons
  document.querySelectorAll(".answer-btn").forEach(btn => {
    btn.disabled = true;
    if (btn.textContent === result.correctAnswer) {
      btn.classList.add("correct");
    } else if (btn.textContent === answer && !result.isCorrect) {
      btn.classList.add("incorrect");
    }
  });

  // Feedback panel
  const panel = document.getElementById("feedback-panel");
  panel.classList.add("visible", result.isCorrect ? "correct" : "incorrect");

  document.getElementById("feedback-icon").textContent = result.isCorrect ? "✓" : "✗";
  document.getElementById("feedback-verdict").textContent = result.isCorrect ? "Correct!" : "Not quite!";
  document.getElementById("feedback-correct-answer").textContent = result.isCorrect ? "" : `Correct answer: ${result.correctAnswer}`;
  document.getElementById("feedback-fact").textContent = result.fact;

  const pointsEl = document.getElementById("feedback-points");
  if (result.isCorrect) {
    pointsEl.textContent = `+${result.pointsEarned} pts${result.multiplier > 1 ? ` (${result.multiplier.toFixed(1)}× streak bonus)` : ""}`;
    pointsEl.className = "feedback-points earned";
  } else {
    pointsEl.textContent = "No points this time";
    pointsEl.className = "feedback-points missed";
  }

  // Update score display
  document.getElementById("score-display").textContent = game.getProgress().totalScore.toLocaleString();

  // Update streak
  const streakEl = document.getElementById("streak-display");
  if (result.streak >= 2) {
    streakEl.textContent = `🔥 ${result.streak} streak`;
    streakEl.className = "streak-badge active";
  } else {
    streakEl.textContent = "";
    streakEl.className = "streak-badge";
  }

  // Next button
  const nextBtn = document.getElementById("btn-next");
  nextBtn.style.display = "block";
  if (game.isLastQuestion()) {
    nextBtn.textContent = game.isLastRound() ? "See Final Results →" : "End Round →";
  } else {
    nextBtn.textContent = "Next Question →";
  }
}

document.getElementById("btn-next").addEventListener("click", advanceGame);

function advanceGame() {
  if (game.isLastQuestion()) {
    game.endRound();
    if (game.isLastRound()) {
      renderFinalResults();
      showScreen("screen-results");
    } else {
      renderRoundSummary();
      showScreen("screen-round-summary");
    }
  } else {
    game.nextQuestion();
    renderQuestion();
  }
}

// ─── Round Summary ───────────────────────────────────────────────────────────
function renderRoundSummary() {
  const last = game.roundHistory[game.roundHistory.length - 1];
  document.getElementById("rs-round-num").textContent  = `Round ${last.round} Complete!`;
  document.getElementById("rs-score").textContent      = last.score.toLocaleString();
  document.getElementById("rs-correct").textContent    = `${last.correct} / ${last.total} correct`;
  document.getElementById("rs-total-score").textContent = game.totalScore.toLocaleString();

  const accuracy = Math.round((last.correct / last.total) * 100);
  document.getElementById("rs-accuracy").textContent   = `${accuracy}% accuracy`;
}

document.getElementById("btn-next-round").addEventListener("click", () => {
  game.nextRound();
  renderQuestion();
  showScreen("screen-game");
});

// ─── Final Results ───────────────────────────────────────────────────────────
function renderFinalResults() {
  const stats = game.getFinalStats();

  document.getElementById("final-score").textContent    = stats.totalScore.toLocaleString();
  document.getElementById("final-correct").textContent  = `${stats.totalCorrect} / ${stats.totalQuestions} correct`;
  document.getElementById("final-accuracy").textContent = `${stats.accuracy}% accuracy`;
  document.getElementById("final-streak").textContent   = `Best streak: ${stats.maxStreak}`;
  document.getElementById("final-rating").textContent   = `${stats.rating.emoji} ${stats.rating.label}`;

  const starsEl = document.getElementById("final-stars");
  starsEl.innerHTML = Array.from({ length: 5 }, (_, i) =>
    `<span class="star${i < stats.rating.stars ? " lit" : ""}">★</span>`
  ).join("");

  const histEl = document.getElementById("round-history");
  histEl.innerHTML = stats.roundHistory.map(r => `
    <div class="history-row">
      <span>Round ${r.round}</span>
      <span>${r.correct}/${r.total} correct</span>
      <span class="history-score">${r.score.toLocaleString()} pts</span>
    </div>
  `).join("");
}

document.getElementById("btn-play-again").addEventListener("click", () => {
  game = null;
  showScreen("screen-welcome");
});

document.getElementById("btn-change-settings").addEventListener("click", () => {
  game = null;
  showScreen("screen-setup");
});

// ─── Utilities ───────────────────────────────────────────────────────────────
function shakeElement(el) {
  el.classList.remove("shake");
  void el.offsetWidth;
  el.classList.add("shake");
  el.addEventListener("animationend", () => el.classList.remove("shake"), { once: true });
}

function showToast(msg) {
  const t = document.getElementById("toast");
  t.textContent = msg;
  t.classList.add("visible");
  setTimeout(() => t.classList.remove("visible"), 2800);
}
