def update_state(percepts, state):

    named_percepts = {
        "fever": "yes" if percepts[0] else "no",
        "pain_abdomen": "yes" if percepts[1] else "no",
        "vomiting": "yes" if percepts[2] else "no",
        "cough": "yes" if percepts[3] else "no",
        "pain_chest": "yes" if percepts[4] else "no",
        "tlc": "high" if percepts[5] else "normal",
        "neutrophils": "high" if percepts[6] else "normal",
        "esr": "high" if percepts[7] else "normal",
        "xray": "patch" if percepts[8] else "clear"
    }
    
    state.append(named_percepts)
    print("Updated state with named percepts:", state)
    return state

def simple_reflex_diagnosis(percepts):
    fever, pain_abdomen, vomiting, cough, pain_chest, tlc_high, neutrophils_high, esr_high, xray_patch = percepts
    if (fever and pain_abdomen and vomiting and tlc_high and neutrophils_high and esr_high):
        diagnosis = "Acute Appendicitis"
        treatment = "Surgery"
    elif (fever and cough and pain_chest and tlc_high and neutrophils_high and esr_high and xray_patch):
        diagnosis = "Pneumonia"
        treatment = "Antibiotics"
    elif (fever and cough and pain_chest and tlc_high and neutrophils_high and esr_high):
        diagnosis = "Pneumonia (no X-ray)"
        treatment = "Antibiotics + X-ray"
    else:
        diagnosis = "Unknown"
        treatment = "See doctor"

    print("Diagnosis:", diagnosis)
    print("Treatment:", treatment)
    return diagnosis

print("Enter yes/no for each symptom/test:")
fever = input("Fever? ") == "yes"
pain_abdomen = input("Pain in abdomen? ") == "yes"
vomiting = input("Vomiting? ") == "yes"
cough = input("Cough? ") == "yes"
pain_chest = input("Pain in chest? ") == "yes"
tlc_high = input("TLC high? ") == "yes"
neutrophils_high = input("Neutrophils high? ") == "yes"
esr_high = input("ESR high? ") == "yes"
xray_patch = input("X-ray patch? ") == "yes"

percepts = [fever, pain_abdomen, vomiting, cough, pain_chest, tlc_high, neutrophils_high, esr_high, xray_patch]
state = []

state = update_state(percepts, state)

simple_reflex_diagnosis(percepts)
