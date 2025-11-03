import streamlit as st
import re

# --- Page Config ---
st.set_page_config(page_title="Password Game", page_icon="🔐", layout="centered")
st.title("🔐 The Password Game")

# --- Session state for password input ---
if "password" not in st.session_state:
    st.session_state.password = ""

# --- Function to check rules ---
def check_rules(pwd):
    # Define rules
    rules = [
        "Password must be at least 6 characters long.",
        "Include at least one uppercase letter.",
        "Include at least one lowercase letter.",
        "Include at least one number.",
        "Include at least one special character (!@#$%^&*).",
        "Password should not contain spaces.",
        "Add numbers in the password that sum up to 10.",
        "Password should include a Roman numeral (I, II, III, IV, V, VI, VII, VIII, IX, X).",
        "Password must not contain 'password' word.",
        "Password length must be even."
    ]

    results = []

   
    # Check for Roman numerals I-X anywhere, case-insensitive
    roman_regex = r"(I|II|III|IV|V|VI|VII|VIII|IX|X)"
    ok = re.search(roman_regex, pwd, re.IGNORECASE) is not None


    for idx, rule in enumerate(rules):
        if idx == 0:
            ok = len(pwd) >= 6
        elif idx == 1:
            ok = any(c.isupper() for c in pwd)
        elif idx == 2:
            ok = any(c.islower() for c in pwd)
        elif idx == 3:
            ok = any(c.isdigit() for c in pwd)
        elif idx == 4:
            ok = any(c in "!@#$%^&*" for c in pwd)
        elif idx == 5:
            ok = " " not in pwd
        elif idx == 6:
            digits = [int(d) for d in re.findall(r"\d", pwd)]
            ok = sum(digits) == 10 if digits else False
        elif idx == 7:
            ok = re.search(roman_regex, pwd) is not None
        elif idx == 8:
            ok = "password" not in pwd.lower()
        elif idx == 9:
            ok = len(pwd) % 2 == 0
        results.append((rule, ok))
    return results

# --- Password input (real-time updates) ---
st.text_input("Enter your password:", key="password", placeholder="enter here", on_change=lambda: None)

password = st.session_state.password

if password:
    results = check_rules(password)

    passed_rules = [r for r, ok in results if ok]
    failed_rules = [r for r, ok in results if not ok]

    # Display newest rule on top: next rule at top, then passed rules in descending order
    display_rules = failed_rules[:1] + passed_rules[::-1]

    st.write(f"✅ You passed {len(passed_rules)} out of {len(results)} rules\n")

    # Show rules
    for i, rule in enumerate(display_rules, 1):
        if rule in passed_rules:
            st.success(f"✅ {rule}")
        else:
            st.error(f"❌ {rule}")

# ✅ All rules passed → Congratulatory message
    if len(passed_rules) == len(results):
        st.balloons()
        st.success("🎉 Congratulations! Your password is strong! 🎉")