"""Practical 18: Rule-based expert system for car fault diagnosis."""

RULES = [
    ({"engine_no_start", "lights_dim"}, "Battery is weak or dead"),
    ({"engine_no_start", "fuel_gauge_empty"}, "Out of fuel"),
    ({"engine_overheating", "coolant_low"}, "Coolant leak"),
    ({"brake_noise"}, "Brake pads are worn out"),
    ({"black_smoke"}, "Air filter clogged or too much fuel"),
]
SYMPTOMS = sorted({s for conditions, _ in RULES for s in conditions})


def diagnose(observed):
    return [fault for conditions, fault in RULES if conditions <= observed]


if __name__ == "__main__":
    print("Answer y/n")
    observed = {s for s in SYMPTOMS
                if input(f"{s.replace('_', ' ')}? ").strip().lower() == "y"}
    for fault in diagnose(observed) or ["No rule matched. Visit a mechanic."]:
        print("Diagnosis:", fault)
