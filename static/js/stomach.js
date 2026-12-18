
document.addEventListener("DOMContentLoaded", function () {
    const quiz = document.getElementById("stomachQuiz");
    const result = document.getElementById("quizResult");

    if (!quiz || !result) return;

    quiz.addEventListener("submit", function (event) {
        event.preventDefault();

        const questions = quiz.querySelectorAll(".question-card");
        let score = 0;
        let unanswered = 0;

        questions.forEach(function (question) {
            const correctAnswer = question.dataset.answer;

            const selected = question.querySelector(
                'input[type="radio"]:checked'
            );

            question.classList.remove(
                "correct",
                "incorrect",
                "answered"
            );

            const oldStatus = question.querySelector(".answer-status");

            if (oldStatus) oldStatus.remove();

            question.classList.add("answered");

            const explanation = question.querySelector(".explanation");

            if (!selected) {
                unanswered++;
                question.classList.add("incorrect");

                const status = document.createElement("span");
                status.className = "answer-status";
                status.textContent =
                    "Belum dijawab. Jawaban benar: " +
                    getAnswerText(question, correctAnswer);

                explanation.insertAdjacentElement("beforebegin", status);
                return;
            }

            if (selected.value === correctAnswer) {
                score++;
                question.classList.add("correct");

                const status = document.createElement("span");
                status.className = "answer-status";
                status.textContent = "Benar! Jawabanmu tepat.";

                explanation.insertAdjacentElement("beforebegin", status);
            } else {
                question.classList.add("incorrect");

                const status = document.createElement("span");
                status.className = "answer-status";
                status.textContent =
                    "Belum tepat. Jawaban benar: " +
                    getAnswerText(question, correctAnswer);

                explanation.insertAdjacentElement("beforebegin", status);
            }
        });

        const total = questions.length;
        const percentage = Math.round((score / total) * 100);

        let message = "";

        if (percentage === 100) {
            message = "Luar biasa! Kamu menguasai materi lambung dengan sangat baik.";
        } else if (percentage >= 80) {
            message = "Bagus! Pemahamanmu tentang lambung sudah sangat baik.";
        } else if (percentage >= 60) {
            message = "Cukup baik. Pelajari kembali beberapa materi yang belum tepat.";
        } else {
            message = "Tetap semangat! Yuk, baca kembali materi lambung dan coba lagi.";
        }

        result.innerHTML = `
            <h3>Hasil Kuis</h3>
            <p>
                Nilai kamu:
                <strong>${score} / ${total} (${percentage}%)</strong>
            </p>
            <p>Jawaban benar: ${score}</p>
            <p>Jawaban salah: ${total - score}</p>
            <p>${message}</p>
        `;

        result.classList.add("show");

        result.scrollIntoView({
            behavior: "smooth",
            block: "center"
        });
    });

    function getAnswerText(question, answerValue) {
        const correctInput = question.querySelector(
            `input[value="${answerValue}"]`
        );

        if (!correctInput) return answerValue;

        return correctInput.parentElement.textContent.trim();
    }
});
