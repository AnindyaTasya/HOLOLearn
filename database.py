
import sqlite3
import os
import random
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_DIR = os.path.join(BASE_DIR, "database")
DB_PATH = os.path.join(DB_DIR, "hololearn.db")


# =========================================
# BANK SOAL AWAL
# =========================================

QUESTION_BANK = [
    # BRAIN - 4 SOAL
    {
        "organ": "brain",
        "question": "Bagian otak yang berperan penting dalam mengatur keseimbangan dan koordinasi gerak adalah ...",
        "options": [
            "Cerebrum",
            "Cerebellum",
            "Medulla oblongata",
            "Thalamus"
        ],
        "answer": 1,
        "explanation": "Cerebellum atau otak kecil berperan dalam koordinasi gerakan, keseimbangan, dan postur tubuh."
    },
    {
        "organ": "brain",
        "question": "Bagian otak yang berperan dalam fungsi berpikir, memori, dan kesadaran adalah ...",
        "options": [
            "Cerebrum",
            "Cerebellum",
            "Pons",
            "Medulla spinalis"
        ],
        "answer": 0,
        "explanation": "Cerebrum merupakan bagian terbesar otak yang berperan dalam fungsi kognitif, memori, persepsi, dan gerakan sadar."
    },
    {
        "organ": "brain",
        "question": "Bagian lobus otak yang terutama berperan dalam pemrosesan informasi visual adalah ...",
        "options": [
            "Frontal",
            "Parietal",
            "Temporal",
            "Occipital"
        ],
        "answer": 3,
        "explanation": "Lobus occipital merupakan pusat utama pemrosesan informasi visual."
    },
    {
        "organ": "brain",
        "question": "Sel yang berfungsi menghantarkan impuls saraf disebut ...",
        "options": [
            "Eritrosit",
            "Neuron",
            "Trombosit",
            "Osteosit"
        ],
        "answer": 1,
        "explanation": "Neuron merupakan sel saraf yang menerima dan menghantarkan informasi melalui impuls listrik dan sinyal kimia."
    },

    # HEART - 4 SOAL
    {
        "organ": "heart",
        "question": "Ruang jantung yang memompa darah kaya oksigen ke seluruh tubuh adalah ...",
        "options": [
            "Atrium kanan",
            "Atrium kiri",
            "Ventrikel kanan",
            "Ventrikel kiri"
        ],
        "answer": 3,
        "explanation": "Ventrikel kiri memompa darah kaya oksigen menuju aorta untuk diedarkan ke seluruh tubuh."
    },
    {
        "organ": "heart",
        "question": "Pembuluh darah yang membawa darah dari jantung menuju paru-paru adalah ...",
        "options": [
            "Aorta",
            "Arteri pulmonalis",
            "Vena pulmonalis",
            "Vena cava"
        ],
        "answer": 1,
        "explanation": "Arteri pulmonalis membawa darah dari ventrikel kanan menuju paru-paru untuk pertukaran gas."
    },
    {
        "organ": "heart",
        "question": "Katup yang terletak di antara atrium kiri dan ventrikel kiri adalah ...",
        "options": [
            "Katup trikuspid",
            "Katup pulmonal",
            "Katup mitral",
            "Katup aorta"
        ],
        "answer": 2,
        "explanation": "Katup mitral atau bikuspid terletak di antara atrium kiri dan ventrikel kiri."
    },
    {
        "organ": "heart",
        "question": "Lapisan otot yang membentuk dinding jantung disebut ...",
        "options": [
            "Perikardium",
            "Endokardium",
            "Miokardium",
            "Pleura"
        ],
        "answer": 2,
        "explanation": "Miokardium adalah lapisan otot jantung yang berkontraksi untuk memompa darah."
    },

    # LUNGS - 3 SOAL
    {
        "organ": "lungs",
        "question": "Tempat utama terjadinya pertukaran oksigen dan karbon dioksida di paru-paru adalah ...",
        "options": [
            "Trakea",
            "Bronkus",
            "Alveolus",
            "Laring"
        ],
        "answer": 2,
        "explanation": "Alveolus merupakan kantung udara kecil yang dikelilingi kapiler darah dan menjadi tempat pertukaran gas."
    },
    {
        "organ": "lungs",
        "question": "Ketika inspirasi normal berlangsung, diafragma akan ...",
        "options": [
            "Relaksasi dan melengkung ke atas",
            "Berkontraksi dan bergerak ke bawah",
            "Tidak mengalami perubahan",
            "Menutup saluran pernapasan"
        ],
        "answer": 1,
        "explanation": "Saat inspirasi, diafragma berkontraksi dan turun sehingga volume rongga dada meningkat."
    },
    {
        "organ": "lungs",
        "question": "Gas yang terutama dikeluarkan tubuh saat ekspirasi adalah ...",
        "options": [
            "Oksigen",
            "Nitrogen",
            "Karbon dioksida",
            "Hidrogen"
        ],
        "answer": 2,
        "explanation": "Karbon dioksida merupakan produk metabolisme sel yang dibawa darah ke paru-paru untuk dikeluarkan."
    },

    # LIVER - 3 SOAL
    {
        "organ": "liver",
        "question": "Cairan yang diproduksi oleh hati untuk membantu pencernaan lemak adalah ...",
        "options": [
            "Insulin",
            "Empedu",
            "Pepsin",
            "Saliva"
        ],
        "answer": 1,
        "explanation": "Hati memproduksi empedu yang membantu emulsifikasi lemak di usus halus."
    },
    {
        "organ": "liver",
        "question": "Unit struktural utama yang menyusun jaringan hati disebut ...",
        "options": [
            "Nefron",
            "Alveolus",
            "Lobulus hepatik",
            "Vili"
        ],
        "answer": 2,
        "explanation": "Lobulus hepatik merupakan unit struktural hati yang tersusun dari hepatosit dan struktur pembuluh terkait."
    },
    {
        "organ": "liver",
        "question": "Salah satu fungsi hati dalam metabolisme karbohidrat adalah ...",
        "options": [
            "Menyimpan glikogen",
            "Menghasilkan urine",
            "Melakukan pertukaran gas",
            "Menghantarkan impuls saraf"
        ],
        "answer": 0,
        "explanation": "Hati menyimpan glukosa dalam bentuk glikogen dan dapat melepaskannya kembali sesuai kebutuhan tubuh."
    },

    # STOMACH - 3 SOAL
    {
        "organ": "stomach",
        "question": "Zat asam utama yang terdapat dalam cairan lambung adalah ...",
        "options": [
            "Asam sulfat",
            "Asam klorida",
            "Asam laktat",
            "Asam asetat"
        ],
        "answer": 1,
        "explanation": "Asam klorida atau HCl menciptakan suasana asam di lambung dan membantu aktivasi pepsinogen."
    },
    {
        "organ": "stomach",
        "question": "Enzim lambung yang berperan dalam pemecahan protein adalah ...",
        "options": [
            "Amilase",
            "Lipase pankreas",
            "Pepsin",
            "Maltase"
        ],
        "answer": 2,
        "explanation": "Pepsin merupakan enzim yang memecah protein menjadi fragmen peptida yang lebih kecil."
    },
    {
        "organ": "stomach",
        "question": "Hasil pencampuran makanan dengan cairan lambung yang berbentuk semi-cair disebut ...",
        "options": [
            "Bolus",
            "Chyme",
            "Empedu",
            "Plasma"
        ],
        "answer": 1,
        "explanation": "Chyme atau kimus adalah campuran makanan dan cairan lambung yang akan diteruskan ke usus halus."
    },

    # KIDNEYS - 3 SOAL
    {
        "organ": "kidneys",
        "question": "Unit fungsional ginjal yang bertanggung jawab dalam pembentukan urine adalah ...",
        "options": [
            "Neuron",
            "Nefron",
            "Alveolus",
            "Lobulus"
        ],
        "answer": 1,
        "explanation": "Nefron merupakan unit fungsional ginjal yang menjalankan proses filtrasi, reabsorpsi, dan sekresi."
    },
    {
        "organ": "kidneys",
        "question": "Proses penyaringan darah pada nefron terutama berlangsung di ...",
        "options": [
            "Glomerulus",
            "Tubulus distal",
            "Duktus kolektivus",
            "Ureter"
        ],
        "answer": 0,
        "explanation": "Glomerulus menyaring plasma darah ke dalam kapsula Bowman melalui proses filtrasi."
    },
    {
        "organ": "kidneys",
        "question": "Saluran yang membawa urine dari ginjal menuju kandung kemih adalah ...",
        "options": [
            "Uretra",
            "Ureter",
            "Arteri renalis",
            "Vena renalis"
        ],
        "answer": 1,
        "explanation": "Ureter merupakan saluran yang mengalirkan urine dari ginjal menuju kandung kemih."
    }
]


# =========================================
# KONEKSI DATABASE
# =========================================

def get_connection():
    os.makedirs(DB_DIR, exist_ok=True)

    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    connection.execute("PRAGMA foreign_keys = ON")

    return connection


# =========================================
# INISIALISASI DATABASE
# =========================================

def init_db():
    with get_connection() as conn:
        conn.executescript("""
            CREATE TABLE IF NOT EXISTS questions (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                organ TEXT NOT NULL,
                question TEXT NOT NULL,
                option_a TEXT NOT NULL,
                option_b TEXT NOT NULL,
                option_c TEXT NOT NULL,
                option_d TEXT NOT NULL,
                correct_answer INTEGER NOT NULL,
                explanation TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS attempts (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                student_name TEXT NOT NULL,
                started_at TEXT NOT NULL,
                completed_at TEXT NOT NULL,
                duration_seconds INTEGER NOT NULL,
                total_questions INTEGER NOT NULL,
                correct_answers INTEGER NOT NULL,
                accuracy REAL NOT NULL,
                time_efficiency REAL NOT NULL,
                fuzzy_score REAL,
                mastery_level TEXT,
                consistency REAL,
                created_at TEXT NOT NULL
            );

            CREATE TABLE IF NOT EXISTS attempt_answers (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                attempt_id INTEGER NOT NULL,
                question_id INTEGER NOT NULL,
                selected_answer INTEGER,
                is_correct INTEGER NOT NULL,
                FOREIGN KEY (attempt_id) REFERENCES attempts(id),
                FOREIGN KEY (question_id) REFERENCES questions(id)
            );
        """)

        count = conn.execute(
            "SELECT COUNT(*) FROM questions"
        ).fetchone()[0]

        # Seed hanya ketika tabel soal masih kosong.
        if count == 0:
            for item in QUESTION_BANK:
                conn.execute("""
                    INSERT INTO questions (
                        organ, question,
                        option_a, option_b, option_c, option_d,
                        correct_answer, explanation
                    )
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?)
                """, (
                    item["organ"],
                    item["question"],
                    *item["options"],
                    item["answer"],
                    item["explanation"]
                ))


# =========================================
# AMBIL 20 SOAL SECARA ACAK
# =========================================

def get_random_questions():
    distribution = {
        "brain": 4,
        "heart": 4,
        "lungs": 3,
        "liver": 3,
        "stomach": 3,
        "kidneys": 3
    }

    selected = []

    with get_connection() as conn:
        for organ, amount in distribution.items():
            rows = conn.execute("""
                SELECT * FROM questions
                WHERE organ = ?
                ORDER BY RANDOM()
                LIMIT ?
            """, (organ, amount)).fetchall()

            if len(rows) < amount:
                raise ValueError(
                    f"Bank soal {organ} belum memiliki {amount} soal."
                )

            selected.extend(dict(row) for row in rows)

    random.shuffle(selected)
    return selected


# =========================================
# SIMPAN HASIL PERCOBAAN
# =========================================

def save_attempt(
    student_name,
    started_at,
    duration_seconds,
    questions,
    answers,
    accuracy,
    time_efficiency,
    fuzzy_score,
    mastery_level,
    consistency
):
    correct_count = 0

    for question in questions:
        selected = answers.get(str(question["id"]))

        if selected is not None and int(selected) == question["correct_answer"]:
            correct_count += 1

    completed_at = datetime.now().isoformat(timespec="seconds")

    with get_connection() as conn:
        cursor = conn.execute("""
            INSERT INTO attempts (
                student_name,
                started_at,
                completed_at,
                duration_seconds,
                total_questions,
                correct_answers,
                accuracy,
                time_efficiency,
                fuzzy_score,
                mastery_level,
                consistency,
                created_at
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            student_name,
            started_at,
            completed_at,
            duration_seconds,
            len(questions),
            correct_count,
            accuracy,
            time_efficiency,
            fuzzy_score,
            mastery_level,
            consistency,
            completed_at
        ))

        attempt_id = cursor.lastrowid

        for question in questions:
            selected = answers.get(str(question["id"]))
            is_correct = (
                selected is not None
                and int(selected) == question["correct_answer"]
            )

            conn.execute("""
                INSERT INTO attempt_answers (
                    attempt_id,
                    question_id,
                    selected_answer,
                    is_correct
                )
                VALUES (?, ?, ?, ?)
            """, (
                attempt_id,
                question["id"],
                int(selected) if selected is not None else None,
                int(is_correct)
            ))

    return attempt_id


# =========================================
# AMBIL DETAIL HASIL
# =========================================

def get_attempt_result(attempt_id):
    with get_connection() as conn:
        attempt = conn.execute("""
            SELECT * FROM attempts WHERE id = ?
        """, (attempt_id,)).fetchone()

        if not attempt:
            return None

        answers = conn.execute("""
            SELECT
                q.organ,
                q.question,
                q.option_a,
                q.option_b,
                q.option_c,
                q.option_d,
                q.correct_answer,
                q.explanation,
                aa.selected_answer,
                aa.is_correct
            FROM attempt_answers aa
            JOIN questions q ON q.id = aa.question_id
            WHERE aa.attempt_id = ?
            ORDER BY aa.id
        """, (attempt_id,)).fetchall()

    return {
        "attempt": dict(attempt),
        "answers": [dict(row) for row in answers]
    }


# =========================================
# RIWAYAT SISWA
# =========================================

def get_student_history(student_name):
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT * FROM attempts
            WHERE LOWER(student_name) = LOWER(?)
            ORDER BY id DESC
        """, (student_name,)).fetchall()

    return [dict(row) for row in rows]


def get_recent_accuracies(student_name, limit=5):
    with get_connection() as conn:
        rows = conn.execute("""
            SELECT accuracy FROM attempts
            WHERE LOWER(student_name) = LOWER(?)
            ORDER BY id DESC
            LIMIT ?
        """, (student_name, limit)).fetchall()

    return [float(row["accuracy"]) for row in rows]
