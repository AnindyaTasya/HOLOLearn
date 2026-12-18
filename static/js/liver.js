
document.addEventListener("DOMContentLoaded", () => {
    const form = document.getElementById("liverQuiz");
    const result = document.getElementById("liverQuizResult");

    if (!form || !result) return;

    const questions = {
        q1: {
            answer: "b",
            correctText: "Hepatosit",
            explanation:
                "Hepatosit merupakan sel utama hati yang menjalankan banyak fungsi, termasuk metabolisme nutrisi, pembentukan protein plasma, dan produksi empedu."
        },
        q2: {
            answer: "a",
            correctText: "Vena porta hepatika",
            explanation:
                "Vena porta hepatika membawa darah yang kaya nutrisi dari saluran pencernaan menuju hati agar berbagai zat dapat diproses."
        },
        q3: {
            answer: "c",
            correctText: "Menyimpan dan memekatkan empedu",
            explanation:
                "Kantung empedu berfungsi menyimpan dan memekatkan empedu yang diproduksi oleh hati. Empedu kemudian dilepaskan ke duodenum ketika diperlukan."
        },
        q4: {
            answer: "a",
            correctText: "Vena sentral",
            explanation:
                "Vena sentral berada di bagian tengah lobulus hepatik. Darah dari sinusoid mengalir menuju vena sentral sebelum meninggalkan hati."
        },
        q5: {
            answer: "b",
            correctText: "Membantu emulsifikasi lemak",
            explanation:
                "Garam empedu membantu memecah gumpalan lemak menjadi tetesan kecil. Proses ini disebut emulsifikasi dan membantu kerja enzim lipase."
        },
        q6: {
            answer: "c",
            correctText: "Membantu membersihkan partikel dan mikroorganisme dari darah",
            explanation:
                "Sel Kupffer adalah makrofag yang berada di sinusoid hati. Sel ini membantu menelan dan menghancurkan mikroorganisme serta partikel asing."
        }
    };

    form.addEventListener("submit", (event) => {
        event.preventDefault();

        let score = 0;
        let unanswered = 0;

        form.querySelectorAll(".question-feedback").forEach(item => {
            item.remove();
        });

        form.querySelectorAll(".question label").forEach(label => {
            label.classList.remove("answer-correct", "answer-wrong");
        });

        Object.entries(questions).forEach(([name, data]) => {
            const question = form.querySelector(
                `.question[data-question="${name}"]`
            );

            const selected = form.querySelector(
                `input[name="${name}"]:checked`
            );

            if (!question) return;

            const correctInput = form.querySelector(
                `input[name="${name}"][value="${data.answer}"]`
            );

            const correctLabel = correctInput?.closest("label");

            const feedback = document.createElement("div");
            feedback.className = "question-feedback";

            if (!selected) {
                unanswered++;

                feedback.classList.add("feedback-unanswered");
                feedback.innerHTML = `
                    <strong>Belum dijawab</strong>
                    <p>Jawaban yang benar: <b>${data.correctText}</b></p>
                    <p>${data.explanation}</p>
                `;
            } else if (selected.value === data.answer) {
                score++;

                selected.closest("label")?.classList.add("answer-correct");

                feedback.classList.add("feedback-correct");
                feedback.innerHTML = `
                    <strong>Jawaban benar!</strong>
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

            question.appendChild(feedback);
        });

        const total = Object.keys(questions).length;
        const percentage = Math.round((score / total) * 100);

        let message;

        if (score === total) {
            message = "Hebat! Semua jawaban kamu benar.";
        } else if (score >= 4) {
            message = "Bagus! Pelajari kembali penjelasan pada soal yang belum tepat.";
        } else if (score >= 2) {
            message = "Kamu sudah mulai memahami materi. Yuk, pelajari kembali bagian yang belum dikuasai.";
        } else {
            message = "Jangan menyerah! Baca kembali materi hati dan coba lagi.";
        }

        result.innerHTML = `
            <div class="score-card">
                <div>HASIL KUIS</div>
                <div class="score-number">${score} / ${total}</div>
                <div class="score-percent">${percentage}%</div>
                <p class="score-message">${message}</p>
                <p class="score-message">
                    Benar: ${score} · Salah: ${total - score - unanswered}
                    · Belum dijawab: ${unanswered}
                </p>
            </div>
        `;

        result.scrollIntoView({
            behavior: "smooth",
            block: "nearest"
        });
    });
});
