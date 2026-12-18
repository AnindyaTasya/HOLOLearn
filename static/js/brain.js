
document.addEventListener("DOMContentLoaded", () => {
    const quizForm = document.getElementById("brainQuiz");
    const result = document.getElementById("quizResult");

    if (!quizForm || !result) return;

    const questions = {
        q1: {
            answer: "b",
            correctText: "Lobus oksipital",
            explanation:
                "Lobus oksipital terletak di bagian belakang cerebrum dan berperan utama dalam memproses informasi visual, seperti warna, bentuk, dan pola."
        },
        q2: {
            answer: "a",
            correctText: "Hippocampus",
            explanation:
                "Hippocampus merupakan struktur di bagian medial lobus temporal yang berperan penting dalam pembentukan memori baru dan proses konsolidasi memori."
        },
        q3: {
            answer: "a",
            correctText: "Mengolah informasi sensorik tubuh",
            explanation:
                "Lobus parietal memproses informasi sensorik seperti sentuhan, tekanan, suhu, dan posisi tubuh. Informasi ini membantu kita memahami kondisi tubuh dan lingkungan."
        },
        q4: {
            answer: "b",
            correctText: "Cerebellum",
            explanation:
                "Cerebellum atau otak kecil membantu mengatur koordinasi gerakan, keseimbangan, postur, dan ketepatan gerakan tubuh."
        },
        q5: {
            answer: "a",
            correctText: "Kemampuan otak untuk berubah dan beradaptasi",
            explanation:
                "Neuroplastisitas adalah kemampuan sistem saraf untuk menyesuaikan diri melalui perubahan koneksi antarneuron sebagai respons terhadap pengalaman dan pembelajaran."
        }
    };

    quizForm.addEventListener("submit", (event) => {
        event.preventDefault();

        let score = 0;
        let unanswered = 0;

        // Hapus hasil koreksi sebelumnya
        quizForm.querySelectorAll(".question-feedback").forEach(item => {
            item.remove();
        });

        quizForm.querySelectorAll(".question label").forEach(label => {
            label.classList.remove("answer-correct", "answer-wrong");
        });

        Object.entries(questions).forEach(([questionName, data], index) => {
            const selected = quizForm.querySelector(
                `input[name="${questionName}"]:checked`
            );

            const questionElement = quizForm.querySelector(
                `input[name="${questionName}"]`
            )?.closest(".question");

            if (!questionElement) return;

            const correctInput = quizForm.querySelector(
                `input[name="${questionName}"][value="${data.answer}"]`
            );

            const correctLabel = correctInput?.closest("label");

            const feedback = document.createElement("div");
            feedback.className = "question-feedback";

            if (!selected) {
                unanswered++;

                feedback.classList.add("feedback-unanswered");
                feedback.innerHTML = `
                    <strong>Belum dijawab</strong>
                    <p>Jawaban yang tepat: ${data.correctText}</p>
                    <p>${data.explanation}</p>
                `;
            } else if (selected.value === data.answer) {
                score++;

                selected.closest("label")?.classList.add("answer-correct");

                feedback.classList.add("feedback-correct");
                feedback.innerHTML = `
                    <strong>Benar!</strong>
                    <p>${data.explanation}</p>
                `;
            } else {
                selected.closest("label")?.classList.add("answer-wrong");
                correctLabel?.classList.add("answer-correct");

                feedback.classList.add("feedback-wrong");
                feedback.innerHTML = `
                    <strong>Jawaban kamu belum tepat.</strong>
                    <p>Jawaban yang benar: <b>${data.correctText}</b></p>
                    <p>${data.explanation}</p>
                `;
            }

            questionElement.appendChild(feedback);
        });

        const percentage = Math.round((score / 5) * 100);

        let message;

        if (score === 5) {
            message = "Hebat! Semua jawaban kamu benar.";
        } else if (score >= 3) {
            message = "Bagus! Pelajari kembali penjelasan pada soal yang masih salah.";
        } else {
            message = "Tetap semangat! Baca kembali materi dan coba lagi.";
        }

        result.innerHTML = `
            <div class="score-heading">HASIL KUIS</div>
            <div class="score-number">${score} / 5</div>
            <div class="score-percentage">${percentage}%</div>
            <p>${message}</p>
            <p class="score-detail">
                Benar: ${score} soal · Salah atau belum dijawab: ${5 - score} soal
            </p>
        `;

        result.scrollIntoView({
            behavior: "smooth",
            block: "nearest"
        });
    });
});
