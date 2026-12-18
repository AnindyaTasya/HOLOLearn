
const kidneyQuestions = [
    {
        answer: "b",
        explanation: "Nefron adalah unit struktural dan fungsional ginjal yang bertugas menyaring darah dan membentuk urine."
    },
    {
        answer: "a",
        explanation: "Filtrasi dimulai di glomerulus. Air dan zat terlarut berukuran kecil disaring menuju kapsula Bowman."
    },
    {
        answer: "c",
        explanation: "Arteri renalis membawa darah menuju ginjal untuk menjalani proses penyaringan."
    },
    {
        answer: "b",
        explanation: "Reabsorpsi merupakan proses penyerapan kembali zat yang masih dibutuhkan tubuh ke dalam darah."
    },
    {
        answer: "c",
        explanation: "Eritropoietin adalah hormon yang diproduksi terutama oleh ginjal dan merangsang sumsum tulang untuk membentuk sel darah merah."
    }
];

const quizForm = document.getElementById("kidneyQuiz");
const quizResult = document.getElementById("quizResult");

quizForm.addEventListener("submit", function(event) {
    event.preventDefault();

    let score = 0;

    kidneyQuestions.forEach((question, index) => {
        const questionNumber = index + 1;
        const selected = document.querySelector(
            `input[name="q${questionNumber}"]:checked`
        );

        const feedback = document.getElementById(
            `feedback${questionNumber}`
        );

        if (!selected) {
            feedback.className = "feedback incorrect";
            feedback.textContent =
                "Belum dijawab. Jawaban yang benar: " +
                getCorrectAnswer(questionNumber) +
                ". " + question.explanation;
            return;
        }

        if (selected.value === question.answer) {
            score++;

            feedback.className = "feedback correct";
            feedback.textContent =
                "Benar! " + question.explanation;
        } else {
            feedback.className = "feedback incorrect";
            feedback.textContent =
                "Belum tepat. Jawaban yang benar: " +
                getCorrectAnswer(questionNumber) +
                ". " + question.explanation;
        }
    });

    const percentage = Math.round(
        (score / kidneyQuestions.length) * 100
    );

    quizResult.style.display = "block";
    quizResult.innerHTML =
        `Nilai kamu: ${score} dari ${kidneyQuestions.length} (${percentage}%).<br>` +
        (score === 5
            ? "Hebat! Kamu sudah memahami materi ginjal dengan baik."
            : "Yuk, pelajari kembali pembahasan jawaban di atas agar semakin paham.");

    quizResult.scrollIntoView({
        behavior: "smooth",
        block: "center"
    });
});

function getCorrectAnswer(questionNumber) {
    const answers = {
        1: "Nefron",
        2: "Glomerulus",
        3: "Arteri renalis",
        4: "Reabsorpsi",
        5: "Eritropoietin"
    };

    return answers[questionNumber];
}
