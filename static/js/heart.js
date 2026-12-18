
document.addEventListener("DOMContentLoaded", function () {
    const quizForm = document.getElementById("heartQuiz");
    const resultBox = document.getElementById("quizResult");

    if (!quizForm || !resultBox) return;

    quizForm.addEventListener("submit", function (event) {
        event.preventDefault();

        const questions = document.querySelectorAll(".question");
        let score = 0;
        let unanswered = 0;

        questions.forEach(function (question) {
            const correctAnswer = question.dataset.answer;
            const selected = question.querySelector("input:checked");
            const explanation = question.querySelector(".explanation");
            const labels = question.querySelectorAll("label");

            labels.forEach(function (label) {
                label.classList.remove("correct-option", "wrong-option");
            });

            const correctInput = question.querySelector(
                `input[value="${correctAnswer}"]`
            );

            const correctLabel = correctInput.closest("label");
            correctLabel.classList.add("correct-option");

            if (!selected) {
                unanswered++;
                explanation.textContent =
                    "Belum dijawab. Jawaban yang benar: " +
                    correctInput.closest("label").textContent.trim() +
                    ". " + explanation.dataset.wrong;

                explanation.className = "explanation show wrong";
                return;
            }

            if (selected.value === correctAnswer) {
                score++;
                explanation.textContent = explanation.dataset.correct;
                explanation.className = "explanation show correct";
            } else {
                selected.closest("label").classList.add("wrong-option");

                explanation.textContent =
                    "Jawabanmu belum tepat. Jawaban yang benar: " +
                    correctInput.closest("label").textContent.trim() +
                    ". " + explanation.dataset.wrong;

                explanation.className = "explanation show wrong";
            }
        });

        const total = questions.length;
        const percentage = Math.round((score / total) * 100);

        let message = "";

        if (percentage === 100) {
            message = "Sempurna! Kamu memahami materi jantung dengan sangat baik.";
        } else if (percentage >= 80) {
            message = "Bagus! Pemahamanmu tentang jantung sudah sangat baik.";
        } else if (percentage >= 60) {
            message = "Cukup baik! Pelajari kembali bagian yang masih keliru.";
        } else {
            message = "Jangan menyerah. Yuk, baca kembali materi dan coba lagi.";
        }

        resultBox.innerHTML = `
            <h3>Hasil Evaluasi</h3>
            <p>Jawaban benar: <strong>${score} dari ${total}</strong></p>
            <p>Nilai akhir: <strong>${percentage}%</strong></p>
            <p>Belum dijawab: <strong>${unanswered}</strong></p>
            <p>${message}</p>
        `;

        resultBox.classList.add("show");
        resultBox.scrollIntoView({
            behavior: "smooth",
            block: "center"
        });
    });
});
