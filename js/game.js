class TriviaGame {
  constructor(settings) {
    this.difficulty = settings.difficulty;
    this.totalRounds = settings.rounds;
    this.categories = settings.categories;

    this.currentRound = 1;
    this.currentQuestionIndex = 0;
    this.questionsPerRound = 10;

    this.totalScore = 0;
    this.roundScore = 0;
    this.streak = 0;
    this.maxStreak = 0;
    this.totalCorrect = 0;

    this.roundHistory = [];
    this.roundQuestions = [];
    this.answered = false;

    this.usedQuestionIds = new Set();
  }

  _filterQuestions() {
    return QUESTIONS.filter(q =>
      this.categories.includes(q.category) &&
      q.difficulty === this.difficulty &&
      !this.usedQuestionIds.has(q.id)
    );
  }

  _filterQuestionsRelaxed() {
    // Widen to ±1 difficulty if not enough questions at exact difficulty
    const exact = this._filterQuestions();
    if (exact.length >= this.questionsPerRound) return exact;

    return QUESTIONS.filter(q =>
      this.categories.includes(q.category) &&
      Math.abs(q.difficulty - this.difficulty) <= 1 &&
      !this.usedQuestionIds.has(q.id)
    );
  }

  _shuffle(arr) {
    const a = [...arr];
    for (let i = a.length - 1; i > 0; i--) {
      const j = Math.floor(Math.random() * (i + 1));
      [a[i], a[j]] = [a[j], a[i]];
    }
    return a;
  }

  loadRound() {
    let pool = this._filterQuestionsRelaxed();
    pool = this._shuffle(pool);
    this.roundQuestions = pool.slice(0, this.questionsPerRound);
    this.roundQuestions.forEach(q => this.usedQuestionIds.add(q.id));
    this.currentQuestionIndex = 0;
    this.roundScore = 0;
    this.roundCorrect = 0;
    this.answered = false;
  }

  getCurrentQuestion() {
    return this.roundQuestions[this.currentQuestionIndex] || null;
  }

  getProgress() {
    return {
      round: this.currentRound,
      totalRounds: this.totalRounds,
      questionNum: this.currentQuestionIndex + 1,
      totalQuestions: this.roundQuestions.length,
      streak: this.streak,
      totalScore: this.totalScore,
      roundScore: this.roundScore,
    };
  }

  calculatePoints(isCorrect) {
    if (!isCorrect) return 0;
    const base = this.difficulty * 100;
    // Streak multiplier: 1.0 base, +0.1 per answer in streak (capped at 3.0)
    const streakMultiplier = Math.min(1 + this.streak * 0.1, 3.0);
    return Math.round(base * streakMultiplier);
  }

  submitAnswer(selectedAnswer) {
    if (this.answered) return null;
    this.answered = true;

    const q = this.getCurrentQuestion();
    const isCorrect = selectedAnswer === q.correct;

    const pointsEarned = this.calculatePoints(isCorrect);

    if (isCorrect) {
      this.streak++;
      this.maxStreak = Math.max(this.maxStreak, this.streak);
      this.totalCorrect++;
      this.roundCorrect = (this.roundCorrect || 0) + 1;
    } else {
      this.streak = 0;
    }

    this.totalScore += pointsEarned;
    this.roundScore += pointsEarned;

    return {
      isCorrect,
      correctAnswer: q.correct,
      pointsEarned,
      streak: this.streak,
      multiplier: Math.min(1 + (this.streak - (isCorrect ? 1 : 0)) * 0.1, 3.0),
      fact: q.fact,
    };
  }

  nextQuestion() {
    this.currentQuestionIndex++;
    this.answered = false;
    return this.currentQuestionIndex < this.roundQuestions.length;
  }

  endRound() {
    this.roundHistory.push({
      round: this.currentRound,
      score: this.roundScore,
      correct: this.roundCorrect || 0,
      total: this.roundQuestions.length,
    });
  }

  nextRound() {
    this.currentRound++;
    this.loadRound();
  }

  isLastQuestion() {
    return this.currentQuestionIndex >= this.roundQuestions.length - 1;
  }

  isLastRound() {
    return this.currentRound >= this.totalRounds;
  }

  getFinalStats() {
    const totalQuestions = this.totalRounds * this.questionsPerRound;
    const accuracy = Math.round((this.totalCorrect / totalQuestions) * 100);
    return {
      totalScore: this.totalScore,
      totalCorrect: this.totalCorrect,
      totalQuestions,
      accuracy,
      maxStreak: this.maxStreak,
      roundHistory: this.roundHistory,
      rating: this._getRating(accuracy),
    };
  }

  _getRating(accuracy) {
    if (accuracy >= 90) return { label: "European Expert", emoji: "🏆", stars: 5 };
    if (accuracy >= 75) return { label: "Grand Tourist", emoji: "⭐", stars: 4 };
    if (accuracy >= 60) return { label: "Savvy Traveller", emoji: "🗺️", stars: 3 };
    if (accuracy >= 40) return { label: "Curious Explorer", emoji: "🧭", stars: 2 };
    return { label: "Aspiring Adventurer", emoji: "🌱", stars: 1 };
  }
}
