# 🔐 The Password Game

A fun **real-time password strength game** built with **Python and Streamlit**.  
As you type your password, the game evaluates it against 10 rules and shows which rules are passed or failed.  

The newest rule always appears at the top so you can see progress without scrolling.

---

## **Features**

- Real-time password validation as the user types
- 10 password rules, including:
  1. Minimum 6 characters
  2. At least one uppercase letter
  3. At least one lowercase letter
  4. At least one number
  5. At least one special character (!@#$%^&*)
  6. No spaces allowed
  7. Numbers in the password must **sum up to 10**
  8. Must include a **Roman numeral (I-X)**
  9. Cannot contain the word "password"
  10. Password length must be even
- The newest unlocked rule appears on top
- Easy to extend and modify rules
- Works directly in browser with **Streamlit**  

---

## **Installation**

1. Clone this repository:

```bash
git clone <your-repo-url>
cd <your-repo-folder>
