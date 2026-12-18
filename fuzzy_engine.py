
import numpy as np


# =========================================
# MEMBERSHIP FUNCTIONS
# =========================================

def triangular(x, a, b, c):
    if x < a or x > c:
        return 0.0

    if x == b:
        return 1.0

    if x < b:
        return (x - a) / (b - a) if b != a else 1.0

    return (c - x) / (c - b) if c != b else 1.0


def left_shoulder(x, a, b):
    if x <= a:
        return 1.0
    if x >= b:
        return 0.0
    return (b - x) / (b - a)


def right_shoulder(x, a, b):
    if x <= a:
        return 0.0
    if x >= b:
        return 1.0
    return (x - a) / (b - a)


def accuracy_membership(value):
    return {
        "low": left_shoulder(value, 35, 60),
        "medium": triangular(value, 40, 65, 90),
        "high": right_shoulder(value, 75, 95)
    }


def time_membership(value):
    return {
        "low": left_shoulder(value, 30, 55),
        "medium": triangular(value, 35, 65, 90),
        "high": right_shoulder(value, 75, 95)
    }


def consistency_membership(value):
    return {
        "low": left_shoulder(value, 35, 60),
        "medium": triangular(value, 40, 65, 90),
        "high": right_shoulder(value, 75, 95)
    }


# =========================================
# FUZZY MAMDANI
# =========================================

def calculate_mastery(accuracy, time_efficiency, consistency=None):
    accuracy = max(0, min(100, float(accuracy)))
    time_efficiency = max(0, min(100, float(time_efficiency)))

    a = accuracy_membership(accuracy)
    t = time_membership(time_efficiency)

    # Output universe
    universe = np.linspace(0, 100, 1001)

    low_output = np.array([
        left_shoulder(x, 25, 50) for x in universe
    ])

    medium_output = np.array([
        triangular(x, 25, 50, 75) for x in universe
    ])

    high_output = np.array([
        right_shoulder(x, 50, 75) for x in universe
    ])

    aggregated = np.zeros_like(universe)

    rules = []

    if consistency is None:
        # Dua input: akurasi dan efisiensi waktu.
        rules = [
            ("low", "low", "low"),
            ("low", "medium", "low"),
            ("low", "high", "low"),
            ("medium", "low", "medium"),
            ("medium", "medium", "medium"),
            ("medium", "high", "high"),
            ("high", "low", "medium"),
            ("high", "medium", "high"),
            ("high", "high", "high")
        ]

        for acc_label, time_label, output_label in rules:
            strength = min(a[acc_label], t[time_label])

            output = {
                "low": low_output,
                "medium": medium_output,
                "high": high_output
            }[output_label]

            aggregated = np.maximum(
                aggregated,
                np.minimum(strength, output)
            )

    else:
        c = consistency_membership(
            max(0, min(100, float(consistency)))
        )

        # Tiga input: akurasi, efisiensi, konsistensi.
        # Aturan dibuat eksplisit dan dapat dikembangkan.
        for acc_label in ("low", "medium", "high"):
            for time_label in ("low", "medium", "high"):
                for consistency_label in ("low", "medium", "high"):

                    labels = [
                        acc_label,
                        time_label,
                        consistency_label
                    ]

                    low_count = labels.count("low")
                    high_count = labels.count("high")

                    if acc_label == "low" or low_count >= 2:
                        output_label = "low"
                    elif acc_label == "high" and high_count >= 2:
                        output_label = "high"
                    elif (
                        acc_label == "medium"
                        and time_label == "high"
                        and consistency_label == "high"
                    ):
                        output_label = "high"
                    else:
                        output_label = "medium"

                    strength = min(
                        a[acc_label],
                        t[time_label],
                        c[consistency_label]
                    )

                    output = {
                        "low": low_output,
                        "medium": medium_output,
                        "high": high_output
                    }[output_label]

                    aggregated = np.maximum(
                        aggregated,
                        np.minimum(strength, output)
                    )

    area = np.sum(aggregated)

    if area == 0:
        score = accuracy
    else:
        score = float(
            np.sum(universe * aggregated) / area
        )

    if score < 40:
        level = "Rendah"
    elif score < 70:
        level = "Sedang"
    else:
        level = "Tinggi"

    return {
        "score": round(score, 2),
        "level": level,
        "accuracy": round(accuracy, 2),
        "time_efficiency": round(time_efficiency, 2),
        "consistency": (
            round(float(consistency), 2)
            if consistency is not None else None
        ),
        "consistency_available": consistency is not None
    }


# =========================================
# EFISIENSI WAKTU
# =========================================

def calculate_time_efficiency(duration_seconds):
    """
    Target acuan: 45 detik per soal.
    Untuk 20 soal berarti 900 detik atau 15 menit.

    Nilai 100 = selesai dalam atau lebih cepat dari target.
    Nilai menurun secara linear sampai 0 pada 25 menit.

    Ini merupakan parameter awal yang dapat dikalibrasi
    berdasarkan data penggunaan sebenarnya.
    """
    duration_seconds = max(0, float(duration_seconds))

    target_seconds = 20 * 45
    maximum_seconds = 25 * 60

    if duration_seconds <= target_seconds:
        return 100.0

    if duration_seconds >= maximum_seconds:
        return 0.0

    score = (
        (maximum_seconds - duration_seconds)
        / (maximum_seconds - target_seconds)
    ) * 100

    return round(score, 2)


# =========================================
# KONSISTENSI ANTARPERCOBAAN
# =========================================

def calculate_consistency(accuracies):
    """
    Konsistensi dihitung dari kestabilan akurasi.
    Minimal 2 percobaan untuk mulai menghitung.

    Standar deviasi kecil berarti hasil relatif stabil.
    """
    if len(accuracies) < 2:
        return None

    values = np.array(accuracies, dtype=float)

    standard_deviation = float(np.std(values))

    consistency = max(
        0,
        min(100, 100 - (standard_deviation * 2))
    )

    return round(consistency, 2)


# =========================================
# REKOMENDASI BERDASARKAN ORGAN
# =========================================

def generate_recommendations(organ_results):
    recommendations = {
        "brain": "Pelajari kembali struktur otak, lobus, neuron, dan fungsi sistem saraf.",
        "heart": "Pelajari kembali ruang jantung, katup, pembuluh darah, dan sirkulasi.",
        "lungs": "Pelajari kembali alveolus, mekanisme pernapasan, dan pertukaran gas.",
        "liver": "Pelajari kembali lobulus hepatik, empedu, dan metabolisme hati.",
        "stomach": "Pelajari kembali lapisan lambung, enzim pencernaan, dan proses pencernaan.",
        "kidneys": "Pelajari kembali nefron, filtrasi, reabsorpsi, dan pembentukan urine."
    }

    weak_organs = []

    for organ, result in organ_results.items():
        if result["accuracy"] < 70:
            weak_organs.append({
                "organ": organ,
                "accuracy": result["accuracy"],
                "recommendation": recommendations[organ]
            })

    weak_organs.sort(key=lambda item: item["accuracy"])

    return weak_organs
