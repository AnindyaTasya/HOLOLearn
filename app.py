

import os
from flask import Flask, render_template, abort, redirect, url_for, session, request, flash

app = Flask(__name__)

# =========================================
# FLASK SECRET KEY
# =========================================

app.secret_key = os.environ.get(
    "SECRET_KEY",
    "hololearn-development-secret-key-2026"
)

import time
from datetime import datetime

from flask import (
    Flask, render_template, abort, redirect,
    url_for, request, session, flash
)

from database import (
    init_db,
    get_random_questions,
    save_attempt,
    get_attempt_result,
    get_student_history,
    get_recent_accuracies
)

from fuzzy_engine import (
    calculate_mastery,
    calculate_time_efficiency,
    calculate_consistency,
    generate_recommendations
)

# =========================================
# HOLOLEARN - ORGAN DATABASE
# =========================================

ORGANS = {
    "heart": {
        "name": "Heart",
        "scientific_name": "Cor",
        "system": "Circulatory System",
        "image": "models/organs/heart.png",
        "color": "#F59ABB",
        "introduction": (
            "The heart is a muscular organ that works as a pump, "
            "circulating blood throughout the human body."
        ),
        "location": (
            "Located in the chest cavity, between the lungs, "
            "slightly to the left of the center of the chest."
        ),
        "functions": [
            "Pumps oxygen-rich blood to the rest of the body.",
            "Sends oxygen-poor blood to the lungs to receive oxygen.",
            "Helps maintain blood circulation and blood pressure."
        ],
        "facts": [
            "The heart has four chambers: two atria and two ventricles.",
            "Heart valves help keep blood flowing in the correct direction.",
            "The heart muscle is called the myocardium."
        ],
        "related_system": "Circulatory System"
    },

    "brain": {
        "name": "Brain",
        "scientific_name": "Encephalon",
        "system": "Nervous System",
        "image": "models/organs/brain.png",
        "color": "#DDA1F4",
        "introduction": (
            "The brain is the control center of the nervous system. "
            "It processes information and coordinates many activities "
            "throughout the body."
        ),
        "location": (
            "Located inside the skull, where it is protected by the "
            "cranial bones, membranes, and cerebrospinal fluid."
        ),
        "functions": [
            "Processes information from the senses.",
            "Controls voluntary movements and helps regulate automatic functions.",
            "Supports memory, learning, emotions, and decision-making."
        ],
        "facts": [
            "The cerebrum is the largest part of the human brain.",
            "The cerebellum helps coordinate balance and movement.",
            "The brain communicates with the body through the spinal cord and nerves."
        ],
        "related_system": "Nervous System"
    },

    "lungs": {
        "name": "Lungs",
        "scientific_name": "Pulmones",
        "system": "Respiratory System",
        "image": "models/organs/lungs.png",
        "color": "#A7E9C0",
        "introduction": (
            "The lungs are a pair of organs responsible for gas exchange. "
            "They allow oxygen to enter the blood and carbon dioxide "
            "to leave the body."
        ),
        "location": (
            "Located inside the chest cavity, on either side of the heart, "
            "and protected by the rib cage."
        ),
        "functions": [
            "Bring oxygen into the body during inhalation.",
            "Remove carbon dioxide during exhalation.",
            "Exchange gases between the air and blood in the alveoli."
        ],
        "facts": [
            "The right lung has three lobes, while the left lung has two.",
            "Alveoli are tiny air sacs where gas exchange takes place.",
            "The diaphragm helps the lungs expand and contract during breathing."
        ],
        "related_system": "Respiratory System"
    },

    "stomach": {
        "name": "Stomach",
        "scientific_name": "Gaster",
        "system": "Digestive System",
        "image": "models/organs/stomach.png",
        "color": "#FFE18A",
        "introduction": (
            "The stomach is a muscular organ that stores food temporarily "
            "and mixes it with gastric juices to begin chemical digestion."
        ),
        "location": (
            "Located in the upper left area of the abdominal cavity, "
            "below the diaphragm."
        ),
        "functions": [
            "Temporarily stores food after it is swallowed.",
            "Mixes food with gastric acid and digestive enzymes.",
            "Turns food into a semi-liquid mixture called chyme."
        ],
        "facts": [
            "The stomach wall contains strong muscular layers.",
            "Gastric acid helps break down food and supports digestion.",
            "The stomach lining produces mucus that helps protect its wall."
        ],
        "related_system": "Digestive System"
    },

    "kidneys": {
        "name": "Kidneys",
        "scientific_name": "Renes",
        "system": "Urinary System",
        "image": "models/organs/kidneys.png",
        "color": "#F59ABB",
        "introduction": (
            "The kidneys are a pair of bean-shaped organs that filter "
            "the blood, remove waste products, and produce urine."
        ),
        "location": (
            "Located toward the back of the abdominal cavity, "
            "one on each side of the spine."
        ),
        "functions": [
            "Filter waste products and excess substances from the blood.",
            "Regulate the body's water and electrolyte balance.",
            "Help regulate blood pressure and support red blood cell production."
        ],
        "facts": [
            "Each kidney contains approximately one million nephrons.",
            "Nephrons are the functional units responsible for filtration.",
            "Urine travels from the kidneys to the bladder through the ureters."
        ],
        "related_system": "Urinary System"
    },

    "liver": {
        "name": "Liver",
        "scientific_name": "Hepar",
        "system": "Digestive System",
        "image": "models/organs/Liver.png",
        "color": "#DDA1F4",
        "introduction": (
            "The liver is a large organ that performs many important "
            "metabolic functions, processes nutrients, and produces bile."
        ),
        "location": (
            "Located mainly in the upper right area of the abdominal cavity, "
            "just below the diaphragm."
        ),
        "functions": [
            "Produces bile to help digest fats.",
            "Processes nutrients absorbed from the digestive tract.",
            "Stores glycogen and helps regulate blood glucose.",
            "Processes various substances and helps remove toxins from the blood."
        ],
        "facts": [
            "The liver is the largest internal solid organ in the human body.",
            "It can regenerate some of its tissue after partial removal.",
            "The liver stores certain vitamins and minerals."
        ],
        "related_system": "Digestive and Metabolic Functions"
    }
}


# =========================================
# HOMEPAGE
# =========================================

@app.route("/")
def home():
    return render_template("index.html")


# =========================================
# LEARNING CENTER
# =========================================

@app.route("/learning")
def learning_center():
    return render_template("learning.html", organs=ORGANS)


# =========================================
# BRAIN LEARNING MODULE
# =========================================

@app.route("/learning/brain")
def brain_learning():
    return render_template("brain.html")


# =========================================
# LIVER LEARNING MODULE
# =========================================

@app.route("/learning/liver")
def liver_learning():
    return render_template("liver.html")

# =========================================
# HEART LEARNING MODULE
# =========================================

@app.route("/learning/heart")
def heart_learning():
    return render_template("heart.html")

# =========================================
# LUNGS LEARNING MODULE
# =========================================

@app.route("/learning/lungs")
def lungs_learning():
    return render_template("lungs.html")

# =========================================
# STOMACH LEARNING MODULE
# =========================================

@app.route("/learning/stomach")
def stomach_learning():
    return render_template("stomach.html")

# =========================================
# KIDNEY LEARNING MODULE
# =========================================
@app.route("/learning/kidney")
def kidney_learning():
    return render_template("kidney.html")

# =========================================
# OLD ORGAN URL REDIRECT
# =========================================

@app.route("/organ/<slug>")
def organ_detail(slug):
    if slug in ("brain", "liver"):
        return redirect(url_for(f"{slug}_learning"))

    if slug in ORGANS:
        return redirect(url_for("learning_center"))

    abort(404)


# =========================================
# QUIZ CENTER
# =========================================

QUIZ_DURATION = 25 * 60


@app.route("/quiz", methods=["GET", "POST"])
def quiz_center():
    if request.method == "POST":
        student_name = request.form.get("student_name", "").strip()

        if not student_name:
            flash("Masukkan nama terlebih dahulu.", "error")
            return redirect(url_for("quiz_center"))

        if len(student_name) > 80:
            flash("Nama maksimal 80 karakter.", "error")
            return redirect(url_for("quiz_center"))

        try:
            questions = get_random_questions()
        except ValueError as error:
            flash(str(error), "error")
            return redirect(url_for("quiz_center"))

        session["quiz"] = {
            "student_name": student_name,
            "question_ids": [q["id"] for q in questions],
            "questions": questions,
            "started_at": datetime.now().isoformat(timespec="seconds"),
            "start_timestamp": time.time()
        }

        session["quiz_answers"] = {}

        return redirect(url_for("take_quiz"))

    return render_template("quiz.html", mode="start")


@app.route("/quiz/play", methods=["GET", "POST"])
def take_quiz():
    quiz = session.get("quiz")

    if not quiz:
        return redirect(url_for("quiz_center"))

    elapsed = int(time.time() - quiz["start_timestamp"])
    remaining = max(0, QUIZ_DURATION - elapsed)

    questions = quiz["questions"]
    answers = session.get("quiz_answers", {})

    if request.method == "POST":
        question_id = request.form.get("question_id")
        selected = request.form.get("answer")
        action = request.form.get("action", "next")

        valid_ids = {
            str(question["id"]) for question in questions
        }

        if question_id not in valid_ids:
            abort(400)

        if selected in ("0", "1", "2", "3"):
            answers[question_id] = selected
        else:
            answers.pop(question_id, None)

        session["quiz_answers"] = answers

        if time.time() - quiz["start_timestamp"] >= QUIZ_DURATION:
            return redirect(url_for("finish_quiz"))

        current_index = int(
            request.form.get("current_index", 0)
        )

        if action == "finish":
            return redirect(url_for("finish_quiz"))

        if action == "previous":
            current_index = max(0, current_index - 1)
        else:
            current_index = min(
                len(questions) - 1,
                current_index + 1
            )

        return redirect(
            url_for("take_quiz", question=current_index)
        )

    current_index = request.args.get("question", 0, type=int)
    current_index = max(0, min(len(questions) - 1, current_index))

    return render_template(
        "quiz.html",
        mode="play",
        quiz=quiz,
        questions=questions,
        current_index=current_index,
        question=questions[current_index],
        answers=answers,
        remaining=remaining
    )


@app.route("/quiz/finish", methods=["GET", "POST"])
def finish_quiz():
    quiz = session.get("quiz")

    if not quiz:
        return redirect(url_for("quiz_center"))

    questions = quiz["questions"]
    answers = session.get("quiz_answers", {})

    duration = min(
        QUIZ_DURATION,
        max(0, int(time.time() - quiz["start_timestamp"]))
    )

    correct_count = 0

    organ_results = {}

    for question in questions:
        organ = question["organ"]

        if organ not in organ_results:
            organ_results[organ] = {
                "correct": 0,
                "total": 0
            }

        organ_results[organ]["total"] += 1

        selected = answers.get(str(question["id"]))

        if (
            selected is not None
            and int(selected) == question["correct_answer"]
        ):
            correct_count += 1
            organ_results[organ]["correct"] += 1

    accuracy = correct_count / len(questions) * 100

    for organ, result in organ_results.items():
        result["accuracy"] = (
            result["correct"] / result["total"] * 100
        )

    efficiency = calculate_time_efficiency(duration)

    previous_accuracies = get_recent_accuracies(
        quiz["student_name"],
        limit=4
    )

    consistency = calculate_consistency(
        previous_accuracies
    )

    fuzzy_result = calculate_mastery(
        accuracy,
        efficiency,
        consistency
    )

    recommendations = generate_recommendations(
        organ_results
    )

    attempt_id = save_attempt(
        student_name=quiz["student_name"],
        started_at=quiz["started_at"],
        duration_seconds=duration,
        questions=questions,
        answers=answers,
        accuracy=accuracy,
        time_efficiency=efficiency,
        fuzzy_score=fuzzy_result["score"],
        mastery_level=fuzzy_result["level"],
        consistency=consistency
    )

    result = get_attempt_result(attempt_id)

    session.pop("quiz", None)
    session.pop("quiz_answers", None)

    return render_template(
        "quiz_results.html",
        result=result,
        fuzzy=fuzzy_result,
        organ_results=organ_results,
        recommendations=recommendations,
        duration=duration
    )


# =========================================
# PLAYER HISTORY
# =========================================

@app.route("/history")
def player_history():
    student_name = request.args.get("name", "").strip()

    history = []

    if student_name:
        history = get_student_history(student_name)

    return render_template(
        "history.html",
        history=history,
        student_name=student_name
    )


# =========================================
# FUZZY RECOMMENDATION
# =========================================

@app.route("/recommendation")
def recommendation():
    student_name = request.args.get("name", "").strip()

    if not student_name:
        return redirect(url_for("player_history"))

    history = get_student_history(student_name)

    if not history:
        flash("Belum ada riwayat kuis untuk nama tersebut.", "error")
        return redirect(url_for("player_history"))

    latest = history[0]

    result = get_attempt_result(latest["id"])

    organ_results = {}

    for answer in result["answers"]:
        organ = answer["organ"]

        if organ not in organ_results:
            organ_results[organ] = {
                "correct": 0,
                "total": 0
            }

        organ_results[organ]["total"] += 1

        if answer["is_correct"]:
            organ_results[organ]["correct"] += 1

    for organ, data in organ_results.items():
        data["accuracy"] = (
            data["correct"] / data["total"] * 100
        )

    recommendations = generate_recommendations(
        organ_results
    )

    return render_template(
        "recommendation.html",
        student_name=student_name,
        latest=latest,
        organ_results=organ_results,
        recommendations=recommendations
    )

# =========================================
# RUN APPLICATION
# =========================================

if __name__ == "__main__":
    init_db()

    app.run(
        debug=True,
        host="127.0.0.1",
        port=5000
    )

app = Flask(__name__)
app.secret_key = "ganti-dengan-kunci-rahasia-hoLOlearn"